# `tests/export/test_export_pdf.py`

- Source: [tests/export/test_export_pdf.py](../../../../../tests/export/test_export_pdf.py)
- Kind: python
- Lines: 221

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.export.common import ExportError, reorder_bidi_line` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 12, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 13, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 16, via unique basename)

### External (third-party)

- `PIL` (lines 6)
- `pdfplumber` (lines 10)
- `reportlab` (lines 7, 8)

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

- **function `_human_decision`** [L19-23]: `def _human_decision(candidate, reason='verified against page image')`
- **function `_resolve_all_pages`** [L26-33]: `def _resolve_all_pages(document)`
- **function `_draw_lines`** [L36-45]: `def _draw_lines(path, lines, pagesize=LETTER)`
- **function `_build_structure_from_lines`** [L48-52]: `def _build_structure_from_lines(path, lines, **unit_policy_kwargs)`
- **function `_hebrew_translations`** [L55-57]: `def _hebrew_translations(structure, text='טקסט מתורגם לעברית', approved=True)`
- **class `BidiReorderTests(unittest.TestCase)`** [L60-82]
- **test `BidiReorderTests.test_pure_hebrew_word_is_character_reversed`** [L61-62]: `def test_pure_hebrew_word_is_character_reversed(self)`
- **test `BidiReorderTests.test_numbered_list_marker_keeps_its_number_whole`** [L64-69]: `def test_numbered_list_marker_keeps_its_number_whole(self)`
- **test `BidiReorderTests.test_brackets_are_mirrored_when_fully_inside_hebrew_text`** [L71-74]: `def test_brackets_are_mirrored_when_fully_inside_hebrew_text(self)`
- **test `BidiReorderTests.test_latin_citation_island_is_not_reversed_or_mirrored`** [L76-78]: `def test_latin_citation_island_is_not_reversed_or_mirrored(self)`
- **test `BidiReorderTests.test_empty_and_plain_ascii_text_are_unaffected`** [L80-82]: `def test_empty_and_plain_ascii_text_are_unaffected(self)`
- **class `PdfExportStructureTests(unittest.TestCase)`** [L85-165]
- **method `PdfExportStructureTests.setUp`** [L86-89]: `def setUp(self)`
- **test `PdfExportStructureTests.test_heading_hierarchy_paragraph_and_formula_are_rendered_and_traceable`** [L91-110]: `def test_heading_hierarchy_paragraph_and_formula_are_rendered_and_traceable(self)`
- **test `PdfExportStructureTests.test_footnote_note_kind_is_rendered_distinctly_and_recorded`** [L112-124]: `def test_footnote_note_kind_is_rendered_distinctly_and_recorded(self)`
- **test `PdfExportStructureTests.test_image_is_embedded_near_its_caption_node`** [L126-139]: `def test_image_is_embedded_near_its_caption_node(self)`
- **test `PdfExportStructureTests.test_multipage_generation_and_readable_reflow`** [L141-152]: `def test_multipage_generation_and_readable_reflow(self)`
- **test `PdfExportStructureTests.test_rtl_rendering_matches_reorder_function_on_the_physical_page`** [L154-165]: `def test_rtl_rendering_matches_reorder_function_on_the_physical_page(self)`
- **class `PdfExportErrorHandlingTests(unittest.TestCase)`** [L168-204]
- **method `PdfExportErrorHandlingTests.setUp`** [L169-172]: `def setUp(self)`
- **test `PdfExportErrorHandlingTests.test_invalid_structure_raises_specific_clean_exception`** [L174-177]: `def test_invalid_structure_raises_specific_clean_exception(self)`
- **test `PdfExportErrorHandlingTests.test_schema1_structure_is_rejected_with_a_clear_message`** [L179-181]: `def test_schema1_structure_is_rejected_with_a_clear_message(self)`
- **test `PdfExportErrorHandlingTests.test_malformed_translation_mapping_raises_specific_exception`** [L183-188]: `def test_malformed_translation_mapping_raises_specific_exception(self)`
- **test `PdfExportErrorHandlingTests.test_missing_translation_falls_back_to_source_with_recorded_limitation`** [L190-195]: `def test_missing_translation_falls_back_to_source_with_recorded_limitation(self)`
- **test `PdfExportErrorHandlingTests.test_undecodable_image_degrades_gracefully_without_crashing_export`** [L197-204]: `def test_undecodable_image_degrades_gracefully_without_crashing_export(self)`
- **class `InputFormatDeterminesOutputFormatTests(unittest.TestCase)`** [L207-217]
- **test `InputFormatDeterminesOutputFormatTests.test_pdf_input_structure_produces_pdf_bytes_by_default`** [L208-217]: `def test_pdf_input_structure_produces_pdf_bytes_by_default(self)`

