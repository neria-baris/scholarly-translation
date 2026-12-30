# `scholarly_translation/sources/pdf_extract.py`

- Source: [scholarly_translation/sources/pdf_extract.py](../../../../../scholarly_translation/sources/pdf_extract.py)
- Kind: python
- Lines: 267

## Module docstring

> Digital PDF extraction: pdfplumber-based text and geometry extraction into Document records.

## Imports

### Internal (repo files)

- `from ..core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../core/records.py.md) (line 17, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 18, via relative)

### External (third-party)

- `pdfplumber` (lines 15)

### Standard library

- `__future__` (lines 7)
- `hashlib` (lines 9)
- `html` (lines 10)
- `pathlib` (lines 12)
- `statistics` (lines 11)
- `typing` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 173, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 47, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 19, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 14, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 9, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 13, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 23, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 20, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 15, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 7, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 84, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 20, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 25, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 21, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 16, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 26, import)

## Top-level constants

- `COLUMN_MIN_CHARS`
- `COLUMN_MIN_LINES`
- `COLUMN_MIN_WIDTH`
- `GUTTER_WIDTH`
- `MAX_FULL_WIDTH`
- `MAX_TABLE_RULES`
- `MIN_BOX_EXTENT`
- `RENDER_DPI`
- `SOURCE_KIND`
- `STAGE_ID`
- `STAGE_VERSION`

## Classes and functions

- **class `ExtractionError(Exception)`** [L26-27] - Raised for invalid, empty, encrypted or missing PDF input. Never carries page content.
- **function `_require_positive_int`** [L30-32]: `def _require_positive_int(value, name: str) -> None`
- **function `_extract_page_lines`** [L35-37]: `def _extract_page_lines(page) -> List[dict]`
- **function `_line_blocks`** [L49-57]: `def _line_blocks(line: dict) -> list` - The line's ``[x0, x1]`` stretches of characters, cut at gaps as wide as a gutter.
- **function `_crosses`** [L60-61]: `def _crosses(blocks: list, x: float) -> bool`
- **function `_characters`** [L64-65]: `def _characters(lines: list) -> list`
- **function `_in_reading_order`** [L68-108]: `def _in_reading_order(page, lines: List[dict]) -> List[dict]` - The page's lines, column by column when a clear gutter parts it into two columns of running
- **function `_span`** [L114-127]: `def _span(low: float, high: float, limit: float) -> tuple` - Clamp a 1-D extent into [0, limit] and give it a positive length.
- **function `_line_box`** [L130-133]: `def _line_box(line: dict, width: float, height: float) -> tuple`
- **function `extract_pdf`** [L136-225]: `def extract_pdf(path, language: str, document_version: int = 1) -> Document` - Extract a digital PDF into a Document. Raises ExtractionError on invalid input.
- **function `render_pages`** [L228-242]: `def render_pages(path, output_dir) -> List[Path]` - Render each PDF page to a PNG at RENDER_DPI for visual comparison. No network.
- **function `write_comparison_html`** [L245-267]: `def write_comparison_html(document: Document, image_paths: List[Path], output_path) -> None` - Write a static, escaped HTML page comparing rendered PDF pages to extracted source_text.

