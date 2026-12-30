# `scholarly_translation/translate/user_glossary.py`

- Source: [scholarly_translation/translate/user_glossary.py](../../../../../scholarly_translation/translate/user_glossary.py)
- Kind: python
- Lines: 150

## Module docstring

> Personal glossary (USER-TERMS): term choices the user keeps across documents.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 12)
- `json` (lines 14)
- `os` (lines 15)
- `pathlib` (lines 18)
- `re` (lines 16)
- `tempfile` (lines 17)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 21, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 43, import)
- [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 16, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 22, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 15, import)

## Top-level constants

- `MAX_FORMS`
- `MAX_NOTE`
- `MAX_SOURCE`
- `MAX_TARGET`
- `MAX_TERMS`
- `SCHEMA`
- `_CJK_RE`
- `_LANGUAGE_RE`

## Classes and functions

- **class `UserGlossaryError(ValueError)`** [L30-31] - Invalid personal glossary input; the (Hebrew) message is shown to the user.
- **function `_clean`** [L34-40]: `def _clean(value, limit, what)`
- **function `normalize`** [L43-71]: `def normalize(terms)` - Validated terms: whitespace collapsed, empty forms dropped, one term per
- **function `load`** [L74-85]: `def load(path)` - The stored terms (``[]`` when the file does not exist yet).
- **function `save`** [L88-101]: `def save(path, terms)` - Validate and atomically replace the stored terms; returns them.
- **function `for_target`** [L104-105]: `def for_target(terms, target_language)`
- **function `parse_text`** [L108-127]: `def parse_text(text, target_language)` - Terms from the UI text form: ``source | other form = target  # note`` per line.
- **function `format_text`** [L130-138]: `def format_text(terms)` - The UI text form of ``terms`` (inverse of ``parse_text``).
- **function `occurs`** [L141-145]: `def occurs(form, text)` - ``form`` occurs in ``text``: a substring for CJK, otherwise a whole word, ignoring case.
- **function `applicable`** [L148-150]: `def applicable(terms, text)` - The terms with at least one form occurring in ``text`` (document order of the terms kept).

