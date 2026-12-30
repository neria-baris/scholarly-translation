# `tests/export/test_pdf_typography.py`

- Source: [tests/export/test_pdf_typography.py](../../../../../tests/export/test_pdf_typography.py)
- Kind: python
- Lines: 127

## Module docstring

> PDF-TYPOGRAPHY: justified body text, two-sided quotation indents, paragraph
> breaks inside a unit, edge punctuation of left-to-right islands and stand-ins
> for punctuation no bundled font can draw.

## Imports

### Internal (repo files)

- `from scholarly_translation.export.common import reorder_bidi_line, substitute_missing_glyphs, resolve_hebrew_font` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 11, via unique basename)
- `from scholarly_translation.export.pdf import MARGIN, PAGE_SIZE, export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 12, via unique basename)

### External (third-party)

- `pdfplumber` (lines 9)

### Standard library

- `io` (lines 4)
- `pathlib` (lines 7)
- `tempfile` (lines 5)
- `unittest` (lines 6)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_pdf import _build_structure_from_lines` (line 13): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_pdf.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `BODY`

## Classes and functions

- **function `_lines`** [L20-27]: `def _lines(content, page=0)` - Return the page's text lines as ``(top, x0, x1)``, top to bottom.
- **class `BidiEdgePunctuationTests(unittest.TestCase)`** [L30-57]
- **test `BidiEdgePunctuationTests.test_comma_after_number_sits_on_the_hebrew_side`** [L31-32]: `def test_comma_after_number_sits_on_the_hebrew_side(self)`
- **test `BidiEdgePunctuationTests.test_closing_period_after_a_bracketed_number_goes_to_the_line_end`** [L34-35]: `def test_closing_period_after_a_bracketed_number_goes_to_the_line_end(self)`
- **test `BidiEdgePunctuationTests.test_bracket_pairs_inside_an_island_are_never_split`** [L37-38]: `def test_bracket_pairs_inside_an_island_are_never_split(self)`
- **test `BidiEdgePunctuationTests.test_list_marker_period_is_drawn_left_of_the_number`** [L40-41]: `def test_list_marker_period_is_drawn_left_of_the_number(self)`
- **test `BidiEdgePunctuationTests.test_wrapped_citation_tail_follows_the_paragraph_direction`** [L43-45]: `def test_wrapped_citation_tail_follows_the_paragraph_direction(self)`
- **test `BidiEdgePunctuationTests.test_percent_stays_with_its_number`** [L47-48]: `def test_percent_stays_with_its_number(self)`
- **test `BidiEdgePunctuationTests.test_number_or_latin_word_glued_to_a_hebrew_prefix_is_not_reversed`** [L50-57]: `def test_number_or_latin_word_glued_to_a_hebrew_prefix_is_not_reversed(self)`
- **class `GlyphSubstituteTests(unittest.TestCase)`** [L60-76]
- **test `GlyphSubstituteTests.test_cjk_angle_brackets_get_a_drawable_stand_in`** [L61-64]: `def test_cjk_angle_brackets_get_a_drawable_stand_in(self)`
- **test `GlyphSubstituteTests.test_exported_pdf_draws_no_cjk_bracket`** [L66-76]: `def test_exported_pdf_draws_no_cjk_bracket(self)`
- **class `LayoutTests(unittest.TestCase)`** [L79-123]
- **method `LayoutTests.setUp`** [L80-82]: `def setUp(self)`
- **method `LayoutTests.export`** [L84-88]: `def export(self, source_lines, texts)`
- **test `LayoutTests.test_paragraph_lines_are_justified_except_the_last`** [L90-98]: `def test_paragraph_lines_are_justified_except_the_last(self)`
- **test `LayoutTests.test_quotation_is_indented_on_both_sides_and_justified`** [L100-107]: `def test_quotation_is_indented_on_both_sides_and_justified(self)`
- **test `LayoutTests.test_left_to_right_quotation_keeps_both_indents`** [L109-114]: `def test_left_to_right_quotation_keeps_both_indents(self)`
- **test `LayoutTests.test_paragraph_break_inside_a_unit_adds_space`** [L116-123]: `def test_paragraph_break_inside_a_unit_adds_space(self)`

