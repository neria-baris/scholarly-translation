# `scholarly_translation/export/html.py`

- Source: [scholarly_translation/export/html.py](../../../../../scholarly_translation/export/html.py)
- Kind: python
- Lines: 178

## Module docstring

> Translated HTML export (LIBRARY-HTML-INSTALLER B1).

## Imports

### Internal (repo files)

- `import html` -> itself (line 20, via same directory)
- `from ..core.article_layout import MARK_TOKEN_RE, footnotes` -> [scholarly_translation/core/article_layout.py](../core/article_layout.py.md) (line 23, via relative)
- `from .common import _BUNDLED_FONT_ROOT, _PDF_FONTS, ExportError, _resolve_bundled_font, normalize_nfc, display_math, ordered_render_units, require_translation, validate_translations_mapping` -> [scholarly_translation/export/common.py](common.py.md) (line 24, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 28, via relative)
- `from ..core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 29, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 30, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 17)
- `base64` (lines 19)
- `re` (lines 21)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 454, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 22, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 20, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 24, import)

## Top-level constants

- `_BASE_CSS`
- `_DEFAULT_TAG`
- `_HEBREW_RE`
- `_LTR_CSS`
- `_SYSTEM_FONT_STACK`
- `_TAG_BY_KIND`

## Classes and functions

- **function `_font_css`** [L73-88]: `def _font_css(font_id)` - Return ``(font-face css, family css value)`` for ``font_id``.
- **function `_escape_text`** [L95-96]: `def _escape_text(text)`
- **function `export_html`** [L99-178]: `def export_html(structure, translations, title, font_id=None) -> bytes` - Render a self-contained HTML page (direction and language of the active target-language

