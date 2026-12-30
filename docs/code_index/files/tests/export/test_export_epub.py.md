# `tests/export/test_export_epub.py`

- Source: [tests/export/test_export_epub.py](../../../../../tests/export/test_export_epub.py)
- Kind: python
- Lines: 566

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.epub_extract import extract_epub` -> [scholarly_translation/sources/epub_extract.py](../../scholarly_translation/sources/epub_extract.py.md) (line 10, via unique basename)
- `from scholarly_translation.export.common import ExportError` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 11, via unique basename)
- `from scholarly_translation.export.epub import export_epub, export_epub_from_document_structure, extract_epub_structure` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 12, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 16, via unique basename)
- `from scholarly_translation.export.epub import _split_across_blocks` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 541, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 437, 503)

### Standard library

- `io` (lines 1)
- `json` (lines 2)
- `pathlib` (lines 7)
- `re` (lines 3)
- `tempfile` (lines 4)
- `unittest` (lines 5)
- `xml` (lines 8)
- `zipfile` (lines 6)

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

- **function `make_epub`** [L19-73]: `def make_epub(path, extra_files=None)` - A small, deterministic EPUB fixture mirroring the real structure
- **function `_translations_for`** [L76-78]: `def _translations_for(structure, prefix='טקסט מתורגם')`
- **class `EpubStructureExtractionTests(unittest.TestCase)`** [L81-104]
- **method `EpubStructureExtractionTests.setUp`** [L82-86]: `def setUp(self)`
- **test `EpubStructureExtractionTests.test_chapter_structure_and_heading_kinds_are_discovered_in_spine_order`** [L88-94]: `def test_chapter_structure_and_heading_kinds_are_discovered_in_spine_order(self)`
- **test `EpubStructureExtractionTests.test_unit_node_links_are_one_to_one_and_traceable`** [L96-104]: `def test_unit_node_links_are_one_to_one_and_traceable(self)`
- **class `EpubExportPreservationTests(unittest.TestCase)`** [L107-179]
- **method `EpubExportPreservationTests.setUp`** [L108-113]: `def setUp(self)`
- **method `EpubExportPreservationTests._rebuild`** [L115-118]: `def _rebuild(self, translations=None)`
- **test `EpubExportPreservationTests.test_package_is_a_valid_zip_with_resolvable_spine_and_manifest`** [L120-130]: `def test_package_is_a_valid_zip_with_resolvable_spine_and_manifest(self)`
- **test `EpubExportPreservationTests.test_css_is_retained_byte_identical_and_still_linked`** [L132-136]: `def test_css_is_retained_byte_identical_and_still_linked(self)`
- **test `EpubExportPreservationTests.test_image_bytes_are_retained_byte_identical`** [L138-140]: `def test_image_bytes_are_retained_byte_identical(self)`
- **test `EpubExportPreservationTests.test_internal_link_target_and_id_survive_translation`** [L142-147]: `def test_internal_link_target_and_id_survive_translation(self)`
- **test `EpubExportPreservationTests.test_external_link_href_survives_inline_flattening`** [L149-154]: `def test_external_link_href_survives_inline_flattening(self)`
- **test `EpubExportPreservationTests.test_hebrew_rtl_semantics_are_added_to_translated_chapters`** [L156-163]: `def test_hebrew_rtl_semantics_are_added_to_translated_chapters(self)`
- **test `EpubExportPreservationTests.test_translated_text_is_substituted_into_existing_block_elements`** [L165-170]: `def test_translated_text_is_substituted_into_existing_block_elements(self)`
- **test `EpubExportPreservationTests.test_manifest_traces_every_rendered_unit_to_its_node`** [L172-179]: `def test_manifest_traces_every_rendered_unit_to_its_node(self)`
- **class `EpubGracefulDegradationTests(unittest.TestCase)`** [L182-237]
- **method `EpubGracefulDegradationTests.setUp`** [L183-188]: `def setUp(self)`
- **test `EpubGracefulDegradationTests.test_block_with_embedded_image_is_left_untranslated_not_dropped`** [L190-229]: `def test_block_with_embedded_image_is_left_untranslated_not_dropped(self)`
- **test `EpubGracefulDegradationTests.test_missing_translation_keeps_original_text_and_records_limitation`** [L231-237]: `def test_missing_translation_keeps_original_text_and_records_limitation(self)`
- **class `EpubErrorHandlingTests(unittest.TestCase)`** [L240-283]
- **method `EpubErrorHandlingTests.setUp`** [L241-243]: `def setUp(self)`
- **test `EpubErrorHandlingTests.test_not_a_zip_file_raises_specific_clean_exception`** [L245-250]: `def test_not_a_zip_file_raises_specific_clean_exception(self)`
- **test `EpubErrorHandlingTests.test_doctype_declaration_is_rejected`** [L252-260]: `def test_doctype_declaration_is_rejected(self)`
- **test `EpubErrorHandlingTests.test_encrypted_chapter_is_rejected`** [L262-270]: `def test_encrypted_chapter_is_rejected(self)`
- **test `EpubErrorHandlingTests.test_export_requires_structure_from_extract_epub_structure`** [L272-276]: `def test_export_requires_structure_from_extract_epub_structure(self)`
- **test `EpubErrorHandlingTests.test_malformed_translations_mapping_is_rejected`** [L278-283]: `def test_malformed_translations_mapping_is_rejected(self)`
- **function `_auto_accept_decisions`** [L286-298]: `def _auto_accept_decisions(document)`
- **function `_canonical_epub_structure`** [L301-303]: `def _canonical_epub_structure(path, **options)`
- **class `ExportFromCanonicalDocumentStructureTests(unittest.TestCase)`** [L306-370] - Session G: export_epub_from_document_structure bridges the
- **method `ExportFromCanonicalDocumentStructureTests.setUp`** [L312-317]: `def setUp(self)`
- **method `ExportFromCanonicalDocumentStructureTests._translations`** [L319-321]: `def _translations(self, prefix='טקסט מתורגם')`
- **test `ExportFromCanonicalDocumentStructureTests.test_produces_a_valid_zip_epub_with_translated_text`** [L323-330]: `def test_produces_a_valid_zip_epub_with_translated_text(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_consecutive_paragraphs_merged_into_one_unit_record_a_limitation`** [L332-342]: `def test_consecutive_paragraphs_merged_into_one_unit_record_a_limitation(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_headings_list_and_quotation_are_never_merged_and_translate_1to1`** [L344-351]: `def test_headings_list_and_quotation_are_never_merged_and_translate_1to1(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_mismatched_epub_raises_export_error_rather_than_mis_mapping`** [L353-366]: `def test_mismatched_epub_raises_export_error_rather_than_mis_mapping(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_requires_schema_2_structure`** [L368-370]: `def test_requires_schema_2_structure(self)`
- **class `MergedUnitSpreadTests(unittest.TestCase)`** [L373-419] - EXPORT-NIQQUD: a unit covering several EPUB blocks never leaves original text behind.
- **method `MergedUnitSpreadTests.setUp`** [L376-384]: `def setUp(self)`
- **method `MergedUnitSpreadTests._export`** [L386-392]: `def _export(self, merged_text)`
- **test `MergedUnitSpreadTests.test_line_per_block_when_counts_match`** [L394-403]: `def test_line_per_block_when_counts_match(self)`
- **test `MergedUnitSpreadTests.test_fewer_lines_empties_blocks_and_records_limitation`** [L405-412]: `def test_fewer_lines_empties_blocks_and_records_limitation(self)`
- **test `MergedUnitSpreadTests.test_more_lines_are_all_kept_in_order`** [L414-419]: `def test_more_lines_are_all_kept_in_order(self)`
- **class `BlockWalkTests(unittest.TestCase)`** [L422-496] - Export finds the blocks extraction found, for new jobs and for jobs saved before walk 2.
- **method `BlockWalkTests._export`** [L428-434]: `def _export(self, epub, structure=None, text=None)`
- **method `BlockWalkTests._epub`** [L436-438]: `def _epub(self, *bodies, **options)`
- **test `BlockWalkTests.test_every_block_is_translated_once_in_place`** [L440-445]: `def test_every_block_is_translated_once_in_place(self)`
- **test `BlockWalkTests.test_a_job_saved_with_the_old_walk_still_exports`** [L447-458]: `def test_a_job_saved_with_the_old_walk_still_exports(self)`
- **test `BlockWalkTests.test_whatever_extraction_accepts_can_be_exported`** [L460-467]: `def test_whatever_extraction_accepts_can_be_exported(self)`
- **test `BlockWalkTests.test_blocks_with_line_breaks_keep_their_own_lines`** [L469-472]: `def test_blocks_with_line_breaks_keep_their_own_lines(self)`
- **test `BlockWalkTests.test_links_never_repeat_their_source_words`** [L474-496]: `def test_links_never_repeat_their_source_words(self)`
- **class `SplitBlockTests(unittest.TestCase)`** [L499-536] - One long EPUB block cut into several units keeps the translation of all of them.
- **method `SplitBlockTests.setUp`** [L502-513]: `def setUp(self)`
- **method `SplitBlockTests._export`** [L515-518]: `def _export(self, translations)`
- **test `SplitBlockTests.test_every_part_is_exported_in_source_order`** [L520-527]: `def test_every_part_is_exported_in_source_order(self)`
- **test `SplitBlockTests.test_missing_part_keeps_its_source_text_and_is_reported`** [L529-536]: `def test_missing_part_keeps_its_source_text_and_is_reported(self)`
- **class `SplitAcrossBlocksTests(unittest.TestCase)`** [L539-546]
- **test `SplitAcrossBlocksTests.test_exact_and_proportional`** [L540-546]: `def test_exact_and_proportional(self)`
- **class `InputFormatDeterminesEpubOutputFormatTests(unittest.TestCase)`** [L549-562]
- **test `InputFormatDeterminesEpubOutputFormatTests.test_epub_input_produces_a_valid_zip_epub_by_default`** [L550-562]: `def test_epub_input_produces_a_valid_zip_epub_by_default(self)`

