# `scholarly_translation/sources/pdf_extract.py`

- Source: [scholarly_translation/sources/pdf_extract.py](../../../../../scholarly_translation/sources/pdf_extract.py)
- Kind: python
- Lines: 280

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
- `pathlib` (lines 12)
- `re` (lines 10)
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

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 47, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 19, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 10, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 9, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 13, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 13, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 7, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 114, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 20, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 25, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 21, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 13, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 24, import)

## Top-level constants

- `COLUMN_MIN_CHARS`
- `COLUMN_MIN_LINES`
- `COLUMN_MIN_WIDTH`
- `DROP_CAP_RE`
- `DROP_CAP_SIZE`
- `GUTTER_WIDTH`
- `MAX_FULL_WIDTH`
- `MAX_TABLE_RULES`
- `MIN_BOX_EXTENT`
- `SOURCE_KIND`
- `STAGE_ID`
- `STAGE_VERSION`

## Classes and functions

- **class `ExtractionError(Exception)`** [L23-24] - Raised for invalid, empty, encrypted or missing PDF input. Never carries page content.
- **function `_require_positive_int`** [L27-29]: `def _require_positive_int(value, name: str) -> None`
- **function `_extract_page_lines`** [L32-34]: `def _extract_page_lines(page) -> List[dict]`
- **function `_line_blocks`** [L46-54]: `def _line_blocks(line: dict) -> list` - The line's ``[x0, x1]`` stretches of characters, cut at gaps as wide as a gutter.
- **function `_crosses`** [L57-58]: `def _crosses(blocks: list, x: float) -> bool`
- **function `_characters`** [L61-62]: `def _characters(lines: list) -> list`
- **function `_in_reading_order`** [L65-105]: `def _in_reading_order(page, lines: List[dict]) -> List[dict]` - The page's lines, column by column when a clear gutter parts it into two columns of running
- **function `_box_of`** [L112-114]: `def _box_of(chars: list) -> dict`
- **function `_drop_cap`** [L117-128]: `def _drop_cap(line: dict)` - ``(letter, rest)`` as two lines when ``line`` is or opens with one enlarged letter; ``rest`` is
- **function `_with_drop_caps`** [L131-151]: `def _with_drop_caps(lines: List[dict], stream: list) -> List[dict]` - A paragraph's enlarged first letter joined to the line it opens, whose height stays that of its
- **function `_is_a_word`** [L154-163]: `def _is_a_word(cap: dict, text: str, rows: List[dict], stream: list) -> bool` - Whether the letter is a word ("A man") and not the start of one ("A|lthough"): the file has a
- **function `_span`** [L169-182]: `def _span(low: float, high: float, limit: float) -> tuple` - Clamp a 1-D extent into [0, limit] and give it a positive length.
- **function `_line_box`** [L185-188]: `def _line_box(line: dict, width: float, height: float) -> tuple`
- **function `extract_pdf`** [L191-280]: `def extract_pdf(path, language: str, document_version: int = 1) -> Document` - Extract a digital PDF into a Document. Raises ExtractionError on invalid input.

