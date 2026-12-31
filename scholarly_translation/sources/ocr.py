"""Local Tesseract OCR fallback for image-only or failed-text pages.

Reads one page for the OCR bundle (schema 1) that scanned_ocr.py builds; never
edits the base Document or its source_text. OCR confidence is not proof of accuracy.
"""
from __future__ import annotations

import contextlib
import hashlib
import json
import math
import re
import statistics
import subprocess
import tempfile
from pathlib import Path
from typing import List, Optional

import pdfplumber
from PIL import Image, ImageOps

from ..core.records import Document

STAGE_ID = "local-ocr"
STAGE_VERSION = 1
SCHEMA_VERSION = 1
RENDER_DPI = 200
LOW_CONFIDENCE_THRESHOLD = 60.0
DROP_CAP_SIZE = 1.8         # an enlarged first letter: times the height of the words beside it

LANGUAGE_MAP = {"en": "eng", "fr": "fra", "ja": "jpn"}

_TSV_HEADER = [
    "level", "page_num", "block_num", "par_num", "line_num", "word_num",
    "left", "top", "width", "height", "conf", "text",
]


def _canonical_document_hash(document: Document) -> str:
    canonical = json.dumps(
        document.to_dict(), ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _engine_version(tesseract_path: str, timeout: float) -> str:
    try:
        result = subprocess.run(
            [tesseract_path, "--version"], capture_output=True, timeout=timeout, check=False
        )
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    lines = (result.stdout or b"").decode("utf-8", errors="replace").splitlines()
    return lines[0].strip() if lines else "unknown"


def _model_file_hash(tessdata_dir: Optional[str], tess_language: str) -> Optional[str]:
    if not tessdata_dir:
        return None
    model_path = Path(tessdata_dir) / f"{tess_language}.traineddata"
    if not model_path.is_file():
        return None
    try:
        return hashlib.sha256(model_path.read_bytes()).hexdigest()
    except OSError:
        return None


def _render_page_image(pdf_path: Path, page_number: int, output_dir: Path) -> Path:
    image_path = output_dir / f"ocr-page-{page_number}.png"
    with pdfplumber.open(pdf_path) as pdf:
        pdf_page = pdf.pages[page_number - 1]
        pdf_page.to_image(resolution=RENDER_DPI).save(str(image_path))
    return image_path


def _run_tesseract_tsv(tesseract_path, image_path, tess_language, tessdata_dir, timeout, *options):
    args = [tesseract_path, str(image_path), "stdout", "-l", tess_language, *options]
    if tessdata_dir:
        args.extend(["--tessdata-dir", str(tessdata_dir)])
    # Explicit renderer selection works with standalone traineddata directories,
    # which need not contain the optional configs/tsv file.
    args.extend(["-c", "tessedit_create_tsv=1"])
    return subprocess.run(args, capture_output=True, timeout=timeout, check=False)


def _parse_tsv(tsv_text: str) -> List[dict]:
    """Deterministically parse Tesseract TSV word-level rows. Raises ValueError on malformed input."""
    lines = tsv_text.splitlines()
    if not lines:
        raise ValueError("empty TSV output")
    header = lines[0].split("\t")
    if header != _TSV_HEADER:
        raise ValueError("unexpected TSV header")
    words = []
    for row in lines[1:]:
        if not row.strip():
            continue
        fields = row.split("\t")
        if len(fields) != len(_TSV_HEADER):
            raise ValueError("malformed TSV row")
        record = dict(zip(_TSV_HEADER, fields))
        try:
            level = int(record["level"])
            block_num = int(record["block_num"])
            par_num = int(record["par_num"])
            line_num = int(record["line_num"])
            word_num = int(record["word_num"])
            left = float(record["left"])
            top = float(record["top"])
            width = float(record["width"])
            height = float(record["height"])
            conf = float(record["conf"])
        except ValueError:
            raise ValueError("malformed TSV numeric field") from None
        text = record["text"]
        if level != 5 or not text.strip():
            continue
        if not math.isfinite(conf) or not (0.0 <= conf <= 100.0):
            raise ValueError(f"confidence out of range: {conf}")
        if any(not math.isfinite(v) for v in (left, top, width, height)) or left < 0 or top < 0 or width <= 0 or height <= 0:
            raise ValueError("negative word dimensions")
        words.append(
            {
                "block_num": block_num,
                "par_num": par_num,
                "line_num": line_num,
                "word_num": word_num,
                "text": text,
                "confidence": conf,
                "pixel_bbox": [left, top, left + width, top + height],
            }
        )
    return words


def _line_key(word):
    return word["block_num"], word["par_num"], word["line_num"]


def _find_drop_caps(words, image):
    """``(boxes, line height)`` of the enlarged letters that open a paragraph. The engine leaves such
    a letter out, and at times the line beside it: they are found by the lines set in beside them,
    with one tall drawn thing filling the space."""
    if not words:
        return [], 0
    height = statistics.median(w["pixel_bbox"][3] - w["pixel_bbox"][1] for w in words)
    lines = {}
    for w in words:
        if w["pixel_bbox"][3] - w["pixel_bbox"][1] < DROP_CAP_SIZE * height:
            lines.setdefault(_line_key(w), []).append(w["pixel_bbox"])
    lines = sorted(([min(b[0] for b in row), min(b[1] for b in row), max(b[2] for b in row), max(b[3] for b in row)]
                    for row in lines.values()), key=lambda b: b[1])
    found = []
    for i, below in enumerate(lines):
        beside = []                                # the lines right above this one that start further in
        for line in reversed(lines[:i]):
            if not 0.8 * height <= line[0] - below[0] <= 12 * height or line[2] < below[0]:
                break
            beside.append(line)
        if not beside:
            continue
        above = max([b[3] for b in lines[:i - len(beside)] if b[2] > below[0]], default=0)
        space = [int(max(0, below[0] - 0.5 * height)), int(above), int(min(b[0] for b in beside) - 2), int(below[1])]
        if space[2] <= space[0] or space[3] <= space[1]:
            continue
        grey = image.crop(space).convert("L")
        if grey.crop((grey.width - 1, 0, grey.width, grey.height)).getextrema()[0] < 128:
            continue                                # it goes on to the right: a frame or a rule
        dark = grey.reduce(3).point(lambda v: 255 if v < 128 else 0)
        ink = dark.getbbox()
        if ink is None:
            continue
        rows = [dark.crop((0, y, dark.width, y + 1)).getbbox() is not None for y in range(ink[1], ink[3])]
        if "0" * (len(rows) // 5 + 1) in "".join("01"[row] for row in rows):     # the marks of a list, not one letter
            continue
        box = [space[0] + 3 * ink[0], space[1] + 3 * ink[1], space[0] + 3 * ink[2], space[1] + 3 * ink[3]]
        if DROP_CAP_SIZE * height <= box[3] - box[1] <= 12 * height and box[0] - below[0] <= height:
            found.append(box)
    return found, height


def _read_drop_caps(words, image_path, read):
    """``words`` with each enlarged first letter joined to the word it opens. The letter is read by
    itself and the page once more without it; one that cannot be read changes nothing. ``read(path,
    *options)`` runs the engine."""
    with Image.open(image_path) as opened:
        image = opened.convert("RGB")
    boxes, height = _find_drop_caps(words, image)
    letters = []
    with tempfile.TemporaryDirectory() as folder:
        for x0, y0, x1, y1 in boxes:
            frame = (x0 - 6, y0 - 6, x1 + 6, y1 + 6)
            letter = image.crop(frame).convert("L")
            paper = letter.histogram().index(max(letter.histogram()))
            letter = ImageOps.expand(letter.point(lambda v: 255 if v > 0.8 * paper else v), 40, 255)
            small = letter.resize((max(1, round(letter.width * 88 / letter.height)), 88), Image.LANCZOS)
            path = Path(folder) / "letter.png"
            # as a word of its own; else, smaller, as one sign: each reads letters that the other misses
            for picture, mode in ((letter, "8"), (small, "10")):
                picture.save(path)
                seen = read(path, "--psm", mode)
                if len(seen) == 1 and re.fullmatch(r"[^\W\d_]", seen[0]["text"]) and seen[0]["text"].isupper():
                    letters.append((seen[0], [x0, y0, x1, y1]))
                    image.paste((paper,) * 3, frame)
                    break
        if not letters:
            return words
        path = Path(folder) / "page.png"
        image.save(path)
        before, words = words, read(path)
    if len(words) < 0.9 * len(before):
        return before
    for seen, box in letters:
        starts = {}
        for w in words:
            starts.setdefault(_line_key(w), w)
        beside = [w for w in starts.values() if w["pixel_bbox"][1] < box[3]
                  and w["pixel_bbox"][3] > box[1] and -height <= w["pixel_bbox"][0] - box[2] <= 2 * height]
        if not beside:
            return before
        first = min(beside, key=lambda w: w["pixel_bbox"][1])
        near = first["pixel_bbox"]
        first_box = [box[0], min(box[1], near[1]), max(box[2], near[2]), max(box[3], near[3])]
        if _stands_alone(seen["text"], first["text"], words):
            words.insert(words.index(first), dict(first, text=seen["text"], confidence=seen["confidence"],
                                                  pixel_bbox=[float(v) for v in box]))
        else:
            first.update(text=seen["text"] + first["text"], pixel_bbox=[float(v) for v in first_box],
                         confidence=min(seen["confidence"], first["confidence"]))
    return words


# shortcut: common words only, so "A|lice" is read as "A lice"; add a word list if such openings turn up
_AFTER_A = frozenset("bout bove gain go head lone long mid mong ny nother part re round side way "
                     "insi lors ucun ucune ujourd uprès ussi utour utre utrefois vant vec".split())


def _stands_alone(letter, rest, words):
    """Whether the letter is a word ("A man") and not the start of one ("A|lthough"). The page tells
    when it has either form; else what cannot open a word ("lthough", "t") belongs to the letter."""
    letter, rest = letter.lower(), re.match(r"\w*", rest.lower()).group(0)
    if letter not in "aioyà" or len(rest) < 2 or letter == "a" and rest in _AFTER_A:
        return False
    known = {part for w in words for part in re.findall(r"\w+", w["text"].lower())}
    if letter + rest in known or rest in known:
        return letter + rest not in known
    return letter in "aià" and bool(re.match(r"[^aeiouyàâéèêëîïôûù]?h?r?l?[aeiouyàâéèêëîïôûù]", rest))


def _reconstruct_text_and_spans(words, pdf_width, pdf_height, image_width, image_height):
    """Group words into lines by block/par/line IDs; join words with a space and
    lines with a newline, tracking exact word offsets. No silent text repair."""
    text_parts: List[str] = []
    word_records = []
    offset = 0
    prev_key = None
    for w in words:
        x0, top, x1, bottom = w["pixel_bbox"]
        if x0 < 0 or top < 0 or x1 > image_width or bottom > image_height:
            raise ValueError("word bbox outside rendered source image")
        key = (w["block_num"], w["par_num"], w["line_num"])
        if prev_key is not None:
            separator = "\n" if key != prev_key else " "
            text_parts.append(separator)
            offset += len(separator)
        start = offset
        text_parts.append(w["text"])
        offset += len(w["text"])
        end = offset
        x0, top, x1, bottom = w["pixel_bbox"]
        pdf_bbox = None
        if pdf_width and pdf_height:
            pdf_bbox = [
                x0 / image_width * pdf_width,
                top / image_height * pdf_height,
                x1 / image_width * pdf_width,
                bottom / image_height * pdf_height,
            ]
        word_records.append(
            {
                "text": w["text"],
                "confidence": w["confidence"],
                "source_char_start": start,
                "source_char_end": end,
                "pixel_bbox": w["pixel_bbox"],
                "pdf_bbox": pdf_bbox,
            }
        )
        prev_key = key
    return "".join(text_parts), word_records


def _error_page_result(page, image_path, image_hash, image_width, image_height, warnings, forced, code, message):
    return {
        "page_id": page.page_id,
        "page_number": page.page_number,
        "image_uri": image_path.resolve().as_uri() if image_path else None,
        "image_hash": image_hash,
        "image_width": image_width,
        "image_height": image_height,
        "pdf_width": page.width,
        "pdf_height": page.height,
        "transcription": "",
        "words": [],
        "status": "needs_human",
        "eligible_for_translation": False,
        "warnings": warnings + ["error"],
        "forced_page_review": forced,
        "error": {"code": code, "message": message},
    }


def _ocr_page(pdf_path, page, tess_language, tesseract_path, tessdata_dir, timeout, output_dir, forced_page_review):
    warnings = ["ocr_unreviewed"]
    if forced_page_review:
        warnings.append("forced_page_review")

    try:
        image_path = _render_page_image(pdf_path, page.page_number, output_dir)
        image_bytes = image_path.read_bytes()
        image_hash = hashlib.sha256(image_bytes).hexdigest()
        with Image.open(image_path) as im:
            image_width, image_height = im.size
    except Exception as exc:
        return _error_page_result(
            page, None, None, None, None, warnings, forced_page_review,
            "render_failed", exc.__class__.__name__,
        )

    try:
        result = _run_tesseract_tsv(tesseract_path, image_path, tess_language, tessdata_dir, timeout)
    except subprocess.TimeoutExpired:
        return _error_page_result(
            page, image_path, image_hash, image_width, image_height, warnings,
            forced_page_review, "timeout", "engine timed out",
        )
    except OSError:
        return _error_page_result(
            page, image_path, image_hash, image_width, image_height, warnings,
            forced_page_review, "engine_unavailable", "engine could not be started",
        )

    if result.returncode != 0:
        return _error_page_result(
            page, image_path, image_hash, image_width, image_height, warnings,
            forced_page_review, "engine_error", "engine exited nonzero",
        )

    tsv_text = (result.stdout or b"").decode("utf-8", errors="replace")
    def read(path, *options):
        again = _run_tesseract_tsv(tesseract_path, path, tess_language, tessdata_dir, timeout, *options)
        return _parse_tsv((again.stdout or b"").decode("utf-8", errors="replace")) if again.returncode == 0 else []

    try:
        words = _parse_tsv(tsv_text)
        with contextlib.suppress(subprocess.TimeoutExpired, OSError):
            words = _read_drop_caps(words, image_path, read)
    except ValueError:
        return _error_page_result(
            page, image_path, image_hash, image_width, image_height, warnings,
            forced_page_review, "malformed_output", "engine output could not be parsed",
        )

    base_result = {
        "page_id": page.page_id,
        "page_number": page.page_number,
        "image_uri": image_path.resolve().as_uri(),
        "image_hash": image_hash,
        "image_width": image_width,
        "image_height": image_height,
        "pdf_width": page.width,
        "pdf_height": page.height,
        "status": "needs_human",
        "eligible_for_translation": False,
        "forced_page_review": forced_page_review,
        "error": None,
    }

    if not words:
        return {
            **base_result,
            "transcription": "",
            "words": [],
            "warnings": warnings + ["empty"],
        }

    try:
        transcription, word_records = _reconstruct_text_and_spans(
            words, page.width, page.height, image_width, image_height
        )
    except ValueError:
        return _error_page_result(page, image_path, image_hash, image_width, image_height,
                                  warnings, forced_page_review, "malformed_output", "invalid word geometry")
    confidences = [w["confidence"] for w in word_records]
    if min(confidences) < LOW_CONFIDENCE_THRESHOLD:
        warnings.append("low_confidence")

    return {
        **base_result,
        "transcription": transcription,
        "words": word_records,
        "warnings": warnings,
    }
