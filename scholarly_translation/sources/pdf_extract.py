"""Digital PDF extraction: pdfplumber-based text and geometry extraction into Document records.

Extraction establishes byte-for-byte source spans and page geometry; it is not
semantic acceptance. Output documents are always status=needs_human with a
layout_unverified warning.
"""
from __future__ import annotations

import hashlib
import html
import statistics
from pathlib import Path
from typing import List

import pdfplumber

from ..core.records import Document, Page, Segment
from ..core.store import deterministic_id

STAGE_ID = "digital-pdf"
STAGE_VERSION = 1
SOURCE_KIND = "pdf"
RENDER_DPI = 110


class ExtractionError(Exception):
    """Raised for invalid, empty, encrypted or missing PDF input. Never carries page content."""


def _require_positive_int(value, name: str) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise ExtractionError(f"{name} must be a positive integer")


def _extract_page_lines(page) -> List[dict]:
    lines = page.extract_text_lines(layout=False, strip=True) or []
    return sorted(lines, key=lambda ln: (round(ln["top"], 2), round(ln["x0"], 2)))


# Two text columns side by side. Every bound errs towards leaving the page as it was extracted.
GUTTER_WIDTH = 8.0          # points free of characters between the columns
COLUMN_MIN_LINES = 8        # in each column
COLUMN_MIN_CHARS = 15       # median line of each column: running text, not table cells
COLUMN_MIN_WIDTH = 0.25     # ... and its width, as a share of the page
MAX_FULL_WIDTH = 0.3        # share of the page's lines that may run across the gutter
MAX_TABLE_RULES = 4         # horizontal rules across the gutter; more of them draw a table


def _line_blocks(line: dict) -> list:
    """The line's ``[x0, x1]`` stretches of characters, cut at gaps as wide as a gutter."""
    blocks = []
    for char in sorted((c for c in line["chars"] if c["text"].strip()), key=lambda c: c["x0"]):
        if blocks and char["x0"] - blocks[-1][1] < GUTTER_WIDTH:
            blocks[-1][1] = max(blocks[-1][1], char["x1"])
        else:
            blocks.append([char["x0"], char["x1"]])
    return blocks


def _crosses(blocks: list, x: float) -> bool:
    return any(x0 < x + GUTTER_WIDTH and x1 > x for x0, x1 in blocks)


def _characters(lines: list) -> list:
    return sorted("".join("".join(line["text"].split()) for line in lines))


def _in_reading_order(page, lines: List[dict]) -> List[dict]:
    """The page's lines, column by column when a clear gutter parts it into two columns of running
    text; any other page comes back unchanged. A line running across the gutter, or set apart at
    the top or bottom (a running header, a page number), stays between what is above and below it."""
    if len(lines) < COLUMN_MIN_LINES:
        return lines
    blocks = [_line_blocks(line) for line in lines]
    middle = range(int(page.width * 0.35), int(page.width * 0.65), 2)
    crossing = {x: sum(_crosses(row, x) for row in blocks) for x in middle}
    fewest = min(crossing.values(), default=len(lines))
    if fewest > MAX_FULL_WIDTH * len(lines):
        return lines
    clear = [x for x in middle if crossing[x] == fewest]
    gutter = clear[len(clear) // 2]
    if sum(edge["x0"] < gutter and edge["x1"] > gutter + GUTTER_WIDTH for edge in page.horizontal_edges) > MAX_TABLE_RULES:
        return lines
    full = [line for line, row in zip(lines, blocks) if _crosses(row, gutter)]
    for line, neighbour in ((lines[0], lines[1]), (lines[-1], lines[-2])):
        distance = max(neighbour["top"] - line["bottom"], line["top"] - neighbour["bottom"])
        if line not in full and distance > line["bottom"] - line["top"]:
            full.append(line)
    taken = {(c["x0"], c["top"], c["text"]) for line in full for c in line["chars"]}
    columns = []
    for right in (False, True):
        side = _extract_page_lines(page.filter(
            lambda o: o["object_type"] == "char" and (o["x0"], o["top"], o["text"]) not in taken
            and ((o["x0"] + o["x1"]) / 2 > gutter + GUTTER_WIDTH / 2) == right))
        if (len(side) < COLUMN_MIN_LINES
                or statistics.median(len(line["text"]) for line in side) < COLUMN_MIN_CHARS
                or statistics.median(line["x1"] - line["x0"] for line in side) < COLUMN_MIN_WIDTH * page.width
                or sum(len(_line_blocks(line)) > 1 for line in side) > len(side) / 3):
            return lines
        columns.append(side)
    left, right = columns
    beside = min(left[-1]["bottom"], right[-1]["bottom"]) - max(left[0]["top"], right[0]["top"])
    if beside < 0.5 * min(side[-1]["bottom"] - side[0]["top"] for side in columns):
        return lines
    keyed = [((sum(f["top"] < line["top"] for f in full), number), line)
             for number, side in ((0, left), (1, right), (2, full)) for line in side]
    ordered = [line for _, line in sorted(keyed, key=lambda item: item[0])]
    return ordered if _characters(ordered) == _characters(lines) else lines


MIN_BOX_EXTENT = 0.01


def _span(low: float, high: float, limit: float) -> tuple:
    """Clamp a 1-D extent into [0, limit] and give it a positive length.

    Unmapped glyphs (pdfplumber's "(cid:N)") can come back with zero width, and
    stray marks can sit slightly off the page; source evidence requires a box
    strictly inside the page, so one such glyph must not reject the document.
    """
    low = min(max(low, 0.0), limit)
    high = min(max(high, 0.0), limit)
    if high - low >= MIN_BOX_EXTENT:
        return low, high
    extent = min(MIN_BOX_EXTENT, limit)
    low = min(low, limit - extent)
    return low, low + extent


def _line_box(line: dict, width: float, height: float) -> tuple:
    x0, x1 = _span(float(line["x0"]), float(line["x1"]), width)
    top, bottom = _span(float(line["top"]), float(line["bottom"]), height)
    return x0, top, x1, bottom


def extract_pdf(path, language: str, document_version: int = 1) -> Document:
    """Extract a digital PDF into a Document. Raises ExtractionError on invalid input."""
    path = Path(path)
    _require_positive_int(document_version, "document_version")
    if not isinstance(language, str) or not language.strip():
        raise ExtractionError("language must be a nonempty string")
    if not path.exists() or not path.is_file():
        raise ExtractionError("PDF not found")
    try:
        raw_bytes = path.read_bytes()
    except OSError:
        raise ExtractionError("PDF could not be accessed") from None
    if not raw_bytes:
        raise ExtractionError("PDF file is empty")

    file_hash = hashlib.sha256(raw_bytes).hexdigest()
    document_id = deterministic_id("digital-pdf-source", file_hash, str(document_version))

    warnings = ["layout_unverified"]
    pages: List[Page] = []

    try:
        with pdfplumber.open(path) as pdf:
            pdf_pages = pdf.pages
            if not pdf_pages:
                raise ExtractionError("PDF has no pages")
            for page_number, pdf_page in enumerate(pdf_pages, start=1):
                page_id = deterministic_id(document_id, "page", str(page_number))
                lines = _in_reading_order(pdf_page, _extract_page_lines(pdf_page))
                page_width, page_height = float(pdf_page.width), float(pdf_page.height)
                pdf_page.close()        # drops the parsed page: a long book would fill the memory

                source_text_parts = []
                segments = []
                offset = 0
                for order, line in enumerate(lines, start=1):
                    text = line["text"]
                    if order > 1:
                        source_text_parts.append("\n")
                        offset += 1
                    start = offset
                    end = start + len(text)
                    source_text_parts.append(text)
                    offset = end
                    segment_id = deterministic_id(page_id, "segment", str(order))
                    segments.append(
                        Segment(
                            segment_id=segment_id,
                            page_id=page_id,
                            order=order,
                            text=text,
                            source_char_start=start,
                            source_char_end=end,
                            bbox=_line_box(line, page_width, page_height),
                        )
                    )
                source_text = "".join(source_text_parts)
                if not segments:
                    warnings.append(f"page_{page_number}_empty_needs_ocr")

                pages.append(
                    Page(
                        page_id=page_id,
                        document_id=document_id,
                        page_number=page_number,
                        segments=segments,
                        width=page_width,
                        height=page_height,
                        source_text=source_text,
                    )
                )
    except ExtractionError:
        raise
    except Exception as exc:
        raise ExtractionError(f"PDF could not be read ({exc.__class__.__name__})") from None

    return Document(
        schema_version=3,
        document_id=document_id,
        document_version=document_version,
        language=language,
        source_kind=SOURCE_KIND,
        source_uri=path.resolve().as_uri(),
        pages=pages,
        stage_id=STAGE_ID,
        stage_version=STAGE_VERSION,
        input_hash=file_hash,
        status="needs_human",
        warnings=warnings,
    )


def render_pages(path, output_dir) -> List[Path]:
    """Render each PDF page to a PNG at RENDER_DPI for visual comparison. No network."""
    path = Path(path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    image_paths = []
    try:
        with pdfplumber.open(path) as pdf:
            for page_number, pdf_page in enumerate(pdf.pages, start=1):
                image_path = output_dir / f"page-{page_number}.png"
                pdf_page.to_image(resolution=RENDER_DPI).save(str(image_path))
                image_paths.append(image_path)
    except Exception as exc:
        raise ExtractionError(f"PDF could not be rendered ({exc.__class__.__name__})") from None
    return image_paths


def write_comparison_html(document: Document, image_paths: List[Path], output_path) -> None:
    """Write a static, escaped HTML page comparing rendered PDF pages to extracted source_text."""
    by_number = {p.page_number: p for p in document.pages}
    sections = []
    for image_path in image_paths:
        page_number = int(Path(image_path).stem.split("-")[-1])
        page = by_number.get(page_number)
        escaped_text = html.escape(page.source_text or "") if page else ""
        sections.append(
            "<section>"
            f"<h2>Page {page_number}</h2>"
            f"<img src=\"{html.escape(Path(image_path).name)}\" alt=\"Page {page_number} render\">"
            f"<pre>{escaped_text}</pre>"
            "</section>"
        )
    html_doc = (
        "<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
        f"<title>{html.escape(document.document_id)} extraction comparison</title>"
        "<style>section{display:grid;grid-template-columns:1fr 1fr;gap:1rem}"
        "h2{grid-column:1/-1}img{max-width:100%}pre{white-space:pre-wrap}</style></head>"
        f"<body><h1>Digital PDF extraction comparison</h1>{''.join(sections)}</body></html>"
    )
    Path(output_path).write_text(html_doc, encoding="utf-8")
