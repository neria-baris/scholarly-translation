# `tests/_article_pdf.py`

- Source: [tests/_article_pdf.py](../../../../tests/_article_pdf.py)
- Kind: python
- Lines: 84

## Module docstring

> Synthetic journal article PDF for ARTICLE-NOTES tests (reportlab, no network).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `reportlab` (lines 6, 7)

### Standard library

- none

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/translate/test_article_notes.py](translate/test_article_notes.py.md) (line 15, import)

## Top-level constants

- `BODY`
- `HEADER`
- `LEFT`
- `NOTE`

## Classes and functions

- **function `_body`** [L15-27]: `def _body(c, y, parts)` - ``parts``: strings, or ("sup", "1") for a raised note mark right after the text.
- **function `_notes`** [L30-36]: `def _notes(c, lines)`
- **function `_frame`** [L39-42]: `def _frame(c, number)`
- **function `build`** [L45-84]: `def build(path)`

