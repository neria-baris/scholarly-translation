# `scholarly_translation/export/pdf.py`

- Source: [scholarly_translation/export/pdf.py](../../../../../scholarly_translation/export/pdf.py)
- Kind: python
- Lines: 424

## Module docstring

> Translated PDF export (Session X).

## Imports

### Internal (repo files)

- `from ..core.article_layout import MARK_TOKEN_RE, display_marks, footnotes` -> [scholarly_translation/core/article_layout.py](../core/article_layout.py.md) (line 30, via relative)
- `from .common import ExportError, display_math, font_runs, mixed_string_width, ordered_render_units, reorder_bidi_line, require_translation, resolve_hebrew_font, substitute_missing_glyphs, validate_translations_mapping, wrap_logical_lines` -> [scholarly_translation/export/common.py](common.py.md) (line 31, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 36, via relative)
- `from ..core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 37, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 38, via relative)

### External (third-party)

- `reportlab` (lines 25, 26, 27, 28)

### Standard library

- `__future__` (lines 19)
- `dataclasses` (lines 23)
- `io` (lines 21)
- `re` (lines 22)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 54, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 13, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 23, import)
- [tests/export/test_pdf_font_selection.py](../../tests/export/test_pdf_font_selection.py.md) (line 16, import)
- [tests/export/test_pdf_typography.py](../../tests/export/test_pdf_typography.py.md) (line 12, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 21, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 25, import)

## Top-level constants

- `FOOTNOTE_LEADING`
- `FOOTNOTE_MAX_SHARE`
- `FOOTNOTE_RULE`
- `FOOTNOTE_STYLE`
- `LINE_LEADING`
- `MARGIN`
- `MAX_JUSTIFY_STRETCH`
- `MIN_SPLIT_LINES`
- `PAGE_SIZE`
- `_DEFAULT_STYLE`
- `_HEBREW_RE`
- `_KEEP_WITH_NEXT`
- `_KEEP_WITH_NEXT_ROOM`
- `_STYLE_BY_KIND`
- `_TITLE_STYLE`

## Classes and functions

- **function `_paragraph_lines`** [L79-86]: `def _paragraph_lines(text, font, size, max_width)` - Wrap ``text`` into ``(logical_line, ends_paragraph)`` pairs: each explicit
- **class `PdfExportResult`** [L90-95] decorators: @dataclass
- **class `_PdfWriter`** [L104-303]
- **method `_PdfWriter.__init__`** [L105-117]: `def __init__(self, font_name, bold_font_name)`
- **method `_PdfWriter._note_line_height`** [L120-121]: `def _note_line_height(self)`
- **method `_PdfWriter._foot_height`** [L123-124]: `def _foot_height(self, lines)`
- **method `_PdfWriter._bottom`** [L126-127]: `def _bottom(self)`
- **method `_PdfWriter._note_lines`** [L129-134]: `def _note_lines(self, label, text)` - The note's wrapped lines as ``(line, ends_paragraph, rtl_paragraph)``.
- **method `_PdfWriter._draw_foot`** [L136-153]: `def _draw_foot(self)`
- **method `_PdfWriter._place_notes`** [L155-173]: `def _place_notes(self, new_lines, line_height)` - Reserve room for ``new_lines`` before drawing a body line of ``line_height`` that holds
- **method `_PdfWriter._new_page`** [L175-182]: `def _new_page(self)`
- **method `_PdfWriter._ensure_room`** [L184-186]: `def _ensure_room(self, needed_height)`
- **method `_PdfWriter.draw_text_block`** [L188-244]: `def draw_text_block(self, kind, text, style=None, notes=None)` - ``notes`` maps a mark label to its note text; the block's ``[^n]`` marks are drawn
- **method `_PdfWriter._draw_line`** [L246-277]: `def _draw_line(self, visual_line, font, size, align, indent=0, indent_end=0, justify=False)` - Draw one visual-order line, switching to a glyph-fallback font for
- **method `_PdfWriter._draw_runs`** [L279-283]: `def _draw_runs(self, text, font, size, x)`
- **method `_PdfWriter.draw_image`** [L285-295]: `def draw_image(self, image_bytes, caption_width_ratio=0.8)`
- **method `_PdfWriter.finish`** [L297-303]: `def finish(self) -> bytes`
- **function `export_pdf`** [L306-424]: `def export_pdf(structure, translations, *, images=None, title=None, font_id=None) -> PdfExportResult` - Render a translated, reflowed, RTL-correct Hebrew PDF.

