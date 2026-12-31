# `scholarly_translation/learning/export.py`

- Source: [scholarly_translation/learning/export.py](../../../../../scholarly_translation/learning/export.py)
- Kind: python
- Lines: 317

## Module docstring

> Deterministic offline exports of complete, immutable learning books.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, fingerprint, prepared_hash, require, validate_catalog, validate_generated, validate_plan, validate_recap, validate_session, validate_source` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 13, via relative)
- `from .render import render_chunk` -> [scholarly_translation/learning/render.py](render.py.md) (line 18, via relative)
- `from .frontmatter import validate_skip, passthrough` -> [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 91, via relative) (inside a function)
- `from .lesson import validate_lesson` -> [scholarly_translation/learning/lesson.py](lesson.py.md) (line 151, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `html` (lines 8)
- `io` (lines 9)
- `re` (lines 10)
- `zipfile` (lines 11)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/epub_preserve.py](epub_preserve.py.md) (line 24, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 906, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 12, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 175, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 102, import)

## Top-level constants

- `_CSS`
- `_EPUB`
- `_LIMITATION`
- `_MODIFIED`
- `_WARNING_LABELS`
- `_XHTML`

## Classes and functions

- **function `_coverage`** [L38-39]: `def _coverage(condition, message)`
- **function `_check_text`** [L42-54]: `def _check_text(value)` - Reject XML 1.0 forbidden characters without dropping any user text.
- **function `_e`** [L57-58]: `def _e(value)`
- **function `_validate`** [L61-156]: `def _validate(source, plans, prepared, session, catalog)`
- **function `_foreign`** [L159-161]: `def _foreign(text, language)`
- **function `_recap`** [L164-208]: `def _recap(recap, pairs, items, language)`
- **function `_chapter_body`** [L211-245]: `def _chapter_body(chapter, recap, pairs, items, language, index, include_meanings)`
- **function `_document`** [L248-253]: `def _document(title, body, *, standalone=False)`
- **function `_epub`** [L256-291]: `def _epub(source, session, bodies)`
- **function `export_learning_book`** [L294-317]: `def export_learning_book(source, plans, prepared, session, catalog, *, format='epub', include_meanings=True)` - Return EPUB3 or standalone HTML bytes, or a specific LearningError.

