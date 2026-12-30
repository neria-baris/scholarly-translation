# `tests/pdf_fixture.py`

- Source: [tests/pdf_fixture.py](../../../../tests/pdf_fixture.py)
- Kind: python
- Lines: 54

## Module docstring

> Tiny original PDF fixtures for Gate 2 digital extraction tests (reportlab-generated, never committed).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `reportlab` (lines 4, 5)

### Standard library

- `__future__` (lines 2)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/sources/test_pdf_extract.py](sources/test_pdf_extract.py.md) (line 16, import)
- [tests/translate/test_document_draft.py](translate/test_document_draft.py.md) (line 19, import)

## Top-level constants

- `PAGE1_LINES`
- `PAGE2_LINES`

## Classes and functions

- **function `_draw_shuffled`** [L26-33]: `def _draw_shuffled(c, height, lines, draw_order)`
- **function `build_two_page_fixture`** [L36-47]: `def build_two_page_fixture(path) -> None` - Two original pages (English, French) with shuffled draw order for reading-order tests.
- **function `build_blank_page_fixture`** [L50-54]: `def build_blank_page_fixture(path) -> None` - Single blank page with no text content, for empty-page/needs_ocr handling.

