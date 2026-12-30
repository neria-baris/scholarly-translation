# `tests/export/test_export_pdf.py`

- Source: [tests/export/test_export_pdf.py](../../../../../tests/export/test_export_pdf.py)
- Kind: python
- Lines: 226

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.export.common import ExportError, reorder_bidi_line` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 11, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 12, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 15, via unique basename)
- `from scholarly_translation.export.common import resolve_hebrew_font` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 136, via unique basename) (inside a function)
- `from scholarly_translation.export.pdf import _PdfWriter` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 137, via unique basename) (inside a function)

### External (third-party)

- `pdfplumber` (lines 9)
- `reportlab` (lines 6, 7)

### Standard library

- `io` (lines 1)
- `pathlib` (lines 4)
- `tempfile` (lines 2)
- `unittest` (lines 3)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `_human_decision`** [L18-22]: `def _human_decision(candidate, reason='verified against page image')`
- **function `_resolve_all_pages`** [L25-32]: `def _resolve_all_pages(document)`
- **function `_draw_lines`** [L35-44]: `def _draw_lines(path, lines, pagesize=LETTER)`
- **function `_build_structure_from_lines`** [L47-51]: `def _build_structure_from_lines(path, lines, **unit_policy_kwargs)`
- **function `_hebrew_translations`** [L54-56]: `def _hebrew_translations(structure, text='טקסט מתורגם לעברית', approved=True)`
- **class `BidiReorderTests(unittest.TestCase)`** [L59-81]
- **test `BidiReorderTests.test_pure_hebrew_word_is_character_reversed`** [L60-61]: `def test_pure_hebrew_word_is_character_reversed(self)`
- **test `BidiReorderTests.test_numbered_list_marker_keeps_its_number_whole`** [L63-68]: `def test_numbered_list_marker_keeps_its_number_whole(self)`
- **test `BidiReorderTests.test_brackets_are_mirrored_when_fully_inside_hebrew_text`** [L70-73]: `def test_brackets_are_mirrored_when_fully_inside_hebrew_text(self)`
- **test `BidiReorderTests.test_latin_citation_island_is_not_reversed_or_mirrored`** [L75-77]: `def test_latin_citation_island_is_not_reversed_or_mirrored(self)`
- **test `BidiReorderTests.test_empty_and_plain_ascii_text_are_unaffected`** [L79-81]: `def test_empty_and_plain_ascii_text_are_unaffected(self)`
- **class `PdfExportStructureTests(unittest.TestCase)`** [L84-179]
- **method `PdfExportStructureTests.setUp`** [L85-88]: `def setUp(self)`
- **test `PdfExportStructureTests.test_heading_hierarchy_paragraph_and_formula_are_rendered_and_traceable`** [L90-109]: `def test_heading_hierarchy_paragraph_and_formula_are_rendered_and_traceable(self)`
- **test `PdfExportStructureTests.test_footnote_note_kind_is_rendered_distinctly_and_recorded`** [L111-123]: `def test_footnote_note_kind_is_rendered_distinctly_and_recorded(self)`
- **test `PdfExportStructureTests.test_a_word_wider_than_the_line_is_broken_and_its_note_stays`** [L125-133]: `def test_a_word_wider_than_the_line_is_broken_and_its_note_stays(self)`
- **test `PdfExportStructureTests.test_marks_follow_their_words_past_a_broken_word`** [L135-144]: `def test_marks_follow_their_words_past_a_broken_word(self)`
- **test `PdfExportStructureTests.test_characters_without_a_glyph_are_recorded`** [L146-153]: `def test_characters_without_a_glyph_are_recorded(self)`
- **test `PdfExportStructureTests.test_multipage_generation_and_readable_reflow`** [L155-166]: `def test_multipage_generation_and_readable_reflow(self)`
- **test `PdfExportStructureTests.test_rtl_rendering_matches_reorder_function_on_the_physical_page`** [L168-179]: `def test_rtl_rendering_matches_reorder_function_on_the_physical_page(self)`
- **class `PdfExportErrorHandlingTests(unittest.TestCase)`** [L182-209]
- **method `PdfExportErrorHandlingTests.setUp`** [L183-186]: `def setUp(self)`
- **test `PdfExportErrorHandlingTests.test_invalid_structure_raises_specific_clean_exception`** [L188-191]: `def test_invalid_structure_raises_specific_clean_exception(self)`
- **test `PdfExportErrorHandlingTests.test_schema1_structure_is_rejected_with_a_clear_message`** [L193-195]: `def test_schema1_structure_is_rejected_with_a_clear_message(self)`
- **test `PdfExportErrorHandlingTests.test_malformed_translation_mapping_raises_specific_exception`** [L197-202]: `def test_malformed_translation_mapping_raises_specific_exception(self)`
- **test `PdfExportErrorHandlingTests.test_missing_translation_falls_back_to_source_with_recorded_limitation`** [L204-209]: `def test_missing_translation_falls_back_to_source_with_recorded_limitation(self)`
- **class `InputFormatDeterminesOutputFormatTests(unittest.TestCase)`** [L212-222]
- **test `InputFormatDeterminesOutputFormatTests.test_pdf_input_structure_produces_pdf_bytes_by_default`** [L213-222]: `def test_pdf_input_structure_produces_pdf_bytes_by_default(self)`

