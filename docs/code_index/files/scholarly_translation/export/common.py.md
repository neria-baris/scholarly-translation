# `scholarly_translation/export/common.py`

- Source: [scholarly_translation/export/common.py](../../../../../scholarly_translation/export/common.py)
- Kind: python
- Lines: 543

## Module docstring

> Shared helpers for the Session X format-preserving export path
> (``export_pdf.py`` / ``export_epub.py``): a specific failure exception,
> translation-mapping validation, document-order unit resolution over the
> canonical ``document_structure`` (schema 2), and a deliberately small,
> documented Hebrew/RTL bidi reordering routine used because this
> environment has no ``rlbidi`` package installed (reportlab's own
> ``wordWrap='RTL'`` support silently falls back to no reordering without
> it -- see module docstring on :func:`reorder_bidi_line`).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `reportlab` (lines 201, 202, 238, 239, 259, 310, 328, 329)

### Standard library

- `__future__` (lines 15)
- `pathlib` (lines 20)
- `re` (lines 17)
- `threading` (lines 18)
- `unicodedata` (lines 19)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/edit.py](../comics/edit.py.md) (line 394, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 711, import)
- [scholarly_translation/comics/typeset.py](../comics/typeset.py.md) (line 20, import)
- [scholarly_translation/export/epub.py](epub.py.md) (line 54, import)
- [scholarly_translation/export/html.py](html.py.md) (line 24, import)
- [scholarly_translation/export/pdf.py](pdf.py.md) (line 29, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 51, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 326, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 223, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 11, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 11, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 136, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 18, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 21, import)
- [tests/export/test_pdf_font_selection.py](../../tests/export/test_pdf_font_selection.py.md) (line 14, import)
- [tests/export/test_pdf_font_selection.py](../../tests/export/test_pdf_font_selection.py.md) (line 15, import)
- [tests/export/test_pdf_typography.py](../../tests/export/test_pdf_typography.py.md) (line 11, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 19, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 22, import)

## Top-level constants

- `_BOLD_CANDIDATES`
- `_BUNDLED_FONT_ROOT`
- `_FALLBACK_FONTS`
- `_GLYPH_SUBSTITUTES`
- `_HEBREW_FONT_CANDIDATES`
- `_HEBREW_RANGE_RE`
- `_KEEP_WITH_NUMBER`
- `_LTR_CHAR`
- `_LTR_RUN_RE`
- `_MIRROR_PAIRS`
- `_PDF_FONTS`

## Classes and functions

- **class `ExportError(Exception)`** [L62-65] - Raised for any export-time failure (invalid structure, missing or
- **function `validate_translations_mapping`** [L68-90]: `def validate_translations_mapping(translations) -> dict` - Validate the caller-supplied ``unit_id -> translation`` mapping.
- **function `require_translation`** [L93-99]: `def require_translation(unit_id: str, translations: dict)` - Return ``(text, approved, status)`` for ``unit_id`` or raise
- **function `ordered_render_units`** [L102-133]: `def ordered_render_units(structure: dict) -> list` - Resolve schema-2 ``units`` into document-ordered render blocks.
- **function `list_pdf_fonts`** [L172-195]: `def list_pdf_fonts() -> list[dict]` - Return the closed set of bundled choices, without local filesystem paths.
- **function `_resolve_bundled_font`** [L198-225]: `def _resolve_bundled_font(font_id)`
- **function `fallback_fonts`** [L236-255]: `def fallback_fonts() -> list` - Register (once) and return the available glyph-fallback font names, in order.
- **function `_glyph_map`** [L258-261]: `def _glyph_map(font_name)`
- **function `font_runs`** [L264-284]: `def font_runs(text: str, font_name: str, fallbacks=None) -> list` - Split ``text`` into ``[(font, substring)]`` runs: each character uses
- **function `substitute_missing_glyphs`** [L287-297]: `def substitute_missing_glyphs(text: str, font_name: str) -> str` - Replace punctuation no available font can draw with a close stand-in
- **function `missing_glyphs`** [L300-306]: `def missing_glyphs(text: str, font_name: str) -> set` - The characters of ``text`` that neither ``font_name`` nor a fallback can draw.
- **function `mixed_string_width`** [L309-311]: `def mixed_string_width(text: str, font_name: str, font_size: float) -> float`
- **function `resolve_hebrew_font`** [L314-355]: `def resolve_hebrew_font(font_id=None)` - Register and return ``(regular_font_name, bold_font_name, limitation)``.
- **function `_is_hebrew_token`** [L358-359]: `def _is_hebrew_token(token: str) -> bool`
- **function `_reverse_hebrew_token`** [L368-374]: `def _reverse_hebrew_token(token: str) -> str` - Reverse one Hebrew token for drawing, mirroring brackets; a number, Latin word or
- **function `reorder_bidi_line`** [L377-417]: `def reorder_bidi_line(text: str, rtl_paragraph: bool = False) -> str` - Return a left-to-right-drawable "visual order" rendering of one
- **function `_reorder_bidi_single_line`** [L420-451]: `def _reorder_bidi_single_line(line: str, rtl_paragraph: bool = False) -> str`
- **function `_is_edge_punctuation`** [L457-458]: `def _is_edge_punctuation(ch: str) -> bool`
- **function `_split_edge_punctuation`** [L461-483]: `def _split_edge_punctuation(run: str)`
- **function `_mirror_reverse`** [L486-487]: `def _mirror_reverse(text: str) -> str`
- **function `_break_word`** [L490-501]: `def _break_word(word: str, font_name: str, font_size: float, max_width: float) -> list` - ``word`` in pieces that fit ``max_width`` (a long URL, Japanese text); a combining mark
- **function `wrap_logical_lines`** [L504-531]: `def wrap_logical_lines(text: str, font_name: str, font_size: float, max_width: float) -> list` - Greedily word-wrap ``text`` (in its original, logical reading order)
- **function `display_math`** [L534-537]: `def display_math(text: str) -> str` - Show protected EPUB formula tokens as their readable form: drop the
- **function `normalize_nfc`** [L540-543]: `def normalize_nfc(text: str) -> str` - Normalize to NFC so precomposed/decomposed Hebrew niqqud or presentation

