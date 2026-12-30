# `tests/export/test_export_epub.py`

- Source: [tests/export/test_export_epub.py](../../../../../tests/export/test_export_epub.py)
- Kind: python
- Lines: 485

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.epub_extract import extract_epub` -> [scholarly_translation/sources/epub_extract.py](../../scholarly_translation/sources/epub_extract.py.md) (line 8, via unique basename)
- `from scholarly_translation.export.common import ExportError` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 9, via unique basename)
- `from scholarly_translation.export.epub import export_epub, export_epub_from_document_structure, extract_epub_structure` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 14, via unique basename)
- `from scholarly_translation.export.epub import _split_across_blocks` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 460, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 422)

### Standard library

- `io` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 2)
- `unittest` (lines 3)
- `xml` (lines 6)
- `zipfile` (lines 4)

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

- **function `make_epub`** [L17-71]: `def make_epub(path, extra_files=None)` - A small, deterministic EPUB fixture mirroring the real structure
- **function `_translations_for`** [L74-76]: `def _translations_for(structure, prefix='טקסט מתורגם')`
- **class `EpubStructureExtractionTests(unittest.TestCase)`** [L79-102]
- **method `EpubStructureExtractionTests.setUp`** [L80-84]: `def setUp(self)`
- **test `EpubStructureExtractionTests.test_chapter_structure_and_heading_kinds_are_discovered_in_spine_order`** [L86-92]: `def test_chapter_structure_and_heading_kinds_are_discovered_in_spine_order(self)`
- **test `EpubStructureExtractionTests.test_unit_node_links_are_one_to_one_and_traceable`** [L94-102]: `def test_unit_node_links_are_one_to_one_and_traceable(self)`
- **class `EpubExportPreservationTests(unittest.TestCase)`** [L105-177]
- **method `EpubExportPreservationTests.setUp`** [L106-111]: `def setUp(self)`
- **method `EpubExportPreservationTests._rebuild`** [L113-116]: `def _rebuild(self, translations=None)`
- **test `EpubExportPreservationTests.test_package_is_a_valid_zip_with_resolvable_spine_and_manifest`** [L118-128]: `def test_package_is_a_valid_zip_with_resolvable_spine_and_manifest(self)`
- **test `EpubExportPreservationTests.test_css_is_retained_byte_identical_and_still_linked`** [L130-134]: `def test_css_is_retained_byte_identical_and_still_linked(self)`
- **test `EpubExportPreservationTests.test_image_bytes_are_retained_byte_identical`** [L136-138]: `def test_image_bytes_are_retained_byte_identical(self)`
- **test `EpubExportPreservationTests.test_internal_link_target_and_id_survive_translation`** [L140-145]: `def test_internal_link_target_and_id_survive_translation(self)`
- **test `EpubExportPreservationTests.test_external_link_href_survives_inline_flattening`** [L147-152]: `def test_external_link_href_survives_inline_flattening(self)`
- **test `EpubExportPreservationTests.test_hebrew_rtl_semantics_are_added_to_translated_chapters`** [L154-161]: `def test_hebrew_rtl_semantics_are_added_to_translated_chapters(self)`
- **test `EpubExportPreservationTests.test_translated_text_is_substituted_into_existing_block_elements`** [L163-168]: `def test_translated_text_is_substituted_into_existing_block_elements(self)`
- **test `EpubExportPreservationTests.test_manifest_traces_every_rendered_unit_to_its_node`** [L170-177]: `def test_manifest_traces_every_rendered_unit_to_its_node(self)`
- **class `EpubGracefulDegradationTests(unittest.TestCase)`** [L180-235]
- **method `EpubGracefulDegradationTests.setUp`** [L181-186]: `def setUp(self)`
- **test `EpubGracefulDegradationTests.test_block_with_embedded_image_is_left_untranslated_not_dropped`** [L188-227]: `def test_block_with_embedded_image_is_left_untranslated_not_dropped(self)`
- **test `EpubGracefulDegradationTests.test_missing_translation_keeps_original_text_and_records_limitation`** [L229-235]: `def test_missing_translation_keeps_original_text_and_records_limitation(self)`
- **class `EpubErrorHandlingTests(unittest.TestCase)`** [L238-281]
- **method `EpubErrorHandlingTests.setUp`** [L239-241]: `def setUp(self)`
- **test `EpubErrorHandlingTests.test_not_a_zip_file_raises_specific_clean_exception`** [L243-248]: `def test_not_a_zip_file_raises_specific_clean_exception(self)`
- **test `EpubErrorHandlingTests.test_doctype_declaration_is_rejected`** [L250-258]: `def test_doctype_declaration_is_rejected(self)`
- **test `EpubErrorHandlingTests.test_encrypted_chapter_is_rejected`** [L260-268]: `def test_encrypted_chapter_is_rejected(self)`
- **test `EpubErrorHandlingTests.test_export_requires_structure_from_extract_epub_structure`** [L270-274]: `def test_export_requires_structure_from_extract_epub_structure(self)`
- **test `EpubErrorHandlingTests.test_malformed_translations_mapping_is_rejected`** [L276-281]: `def test_malformed_translations_mapping_is_rejected(self)`
- **function `_auto_accept_decisions`** [L284-294]: `def _auto_accept_decisions(document)`
- **function `_canonical_epub_structure`** [L297-299]: `def _canonical_epub_structure(path)`
- **class `ExportFromCanonicalDocumentStructureTests(unittest.TestCase)`** [L302-366] - Session G: export_epub_from_document_structure bridges the
- **method `ExportFromCanonicalDocumentStructureTests.setUp`** [L308-313]: `def setUp(self)`
- **method `ExportFromCanonicalDocumentStructureTests._translations`** [L315-317]: `def _translations(self, prefix='טקסט מתורגם')`
- **test `ExportFromCanonicalDocumentStructureTests.test_produces_a_valid_zip_epub_with_translated_text`** [L319-326]: `def test_produces_a_valid_zip_epub_with_translated_text(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_consecutive_paragraphs_merged_into_one_unit_record_a_limitation`** [L328-338]: `def test_consecutive_paragraphs_merged_into_one_unit_record_a_limitation(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_headings_list_and_quotation_are_never_merged_and_translate_1to1`** [L340-347]: `def test_headings_list_and_quotation_are_never_merged_and_translate_1to1(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_mismatched_epub_raises_export_error_rather_than_mis_mapping`** [L349-362]: `def test_mismatched_epub_raises_export_error_rather_than_mis_mapping(self)`
- **test `ExportFromCanonicalDocumentStructureTests.test_requires_schema_2_structure`** [L364-366]: `def test_requires_schema_2_structure(self)`
- **class `MergedUnitSpreadTests(unittest.TestCase)`** [L369-415] - EXPORT-NIQQUD: a unit covering several EPUB blocks never leaves original text behind.
- **method `MergedUnitSpreadTests.setUp`** [L372-380]: `def setUp(self)`
- **method `MergedUnitSpreadTests._export`** [L382-388]: `def _export(self, merged_text)`
- **test `MergedUnitSpreadTests.test_line_per_block_when_counts_match`** [L390-399]: `def test_line_per_block_when_counts_match(self)`
- **test `MergedUnitSpreadTests.test_fewer_lines_empties_blocks_and_records_limitation`** [L401-408]: `def test_fewer_lines_empties_blocks_and_records_limitation(self)`
- **test `MergedUnitSpreadTests.test_more_lines_are_all_kept_in_order`** [L410-415]: `def test_more_lines_are_all_kept_in_order(self)`
- **class `SplitBlockTests(unittest.TestCase)`** [L418-455] - One long EPUB block cut into several units keeps the translation of all of them.
- **method `SplitBlockTests.setUp`** [L421-432]: `def setUp(self)`
- **method `SplitBlockTests._export`** [L434-437]: `def _export(self, translations)`
- **test `SplitBlockTests.test_every_part_is_exported_in_source_order`** [L439-446]: `def test_every_part_is_exported_in_source_order(self)`
- **test `SplitBlockTests.test_missing_part_keeps_its_source_text_and_is_reported`** [L448-455]: `def test_missing_part_keeps_its_source_text_and_is_reported(self)`
- **class `SplitAcrossBlocksTests(unittest.TestCase)`** [L458-465]
- **test `SplitAcrossBlocksTests.test_exact_and_proportional`** [L459-465]: `def test_exact_and_proportional(self)`
- **class `InputFormatDeterminesEpubOutputFormatTests(unittest.TestCase)`** [L468-481]
- **test `InputFormatDeterminesEpubOutputFormatTests.test_epub_input_produces_a_valid_zip_epub_by_default`** [L469-481]: `def test_epub_input_produces_a_valid_zip_epub_by_default(self)`

