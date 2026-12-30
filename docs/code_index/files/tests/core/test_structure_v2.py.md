# `tests/core/test_structure_v2.py`

- Source: [tests/core/test_structure_v2.py](../../../../../tests/core/test_structure_v2.py)
- Kind: python
- Lines: 419

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 9, via unique basename)
- `from scholarly_translation.core.document_structure import classify_line, _split_oversized, _word_count` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.article_layout import find_marks, line_geometry, strip_note_label` -> [scholarly_translation/core/article_layout.py](../../scholarly_translation/core/article_layout.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure, check_continuity, validate_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 12, via unique basename)
- `from scholarly_translation.core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 27, via unique basename) (inside a function)
- `from scholarly_translation.core import source_reading` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 103, via unique basename) (inside a function)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 369, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 382, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 6, 7)

### Standard library

- `copy` (lines 1)
- `hashlib` (lines 370)
- `pathlib` (lines 4)
- `tempfile` (lines 2)
- `unittest` (lines 3, 102)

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

- **function `_human_decision`** [L16-23]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_digital_candidate_for`** [L26-31]: `def _digital_candidate_for(document, page_id)`
- **function `_build_lines_fixture`** [L34-43]: `def _build_lines_fixture(path, lines) -> None`
- **function `_build_pages_fixture`** [L46-56]: `def _build_pages_fixture(path, pages) -> None`
- **function `_extract_and_resolve`** [L59-68]: `def _extract_and_resolve(lines)`
- **class `ParagraphReconstructionTests(unittest.TestCase)`** [L71-97]
- **test `ParagraphReconstructionTests.test_wrapped_lines_merge_into_one_paragraph_node_with_exact_span`** [L72-87]: `def test_wrapped_lines_merge_into_one_paragraph_node_with_exact_span(self)`
- **test `ParagraphReconstructionTests.test_sentence_final_line_does_not_merge_with_next_paragraph`** [L89-97]: `def test_sentence_final_line_does_not_merge_with_next_paragraph(self)`
- **class `ReadingCostTests(unittest.TestCase)`** [L100-115]
- **test `ReadingCostTests.test_document_is_hashed_once_not_once_per_page`** [L101-115]: `def test_document_is_hashed_once_not_once_per_page(self)`
- **class `MultilingualHeuristicTests(unittest.TestCase)`** [L118-152]
- **test `MultilingualHeuristicTests.test_french_and_japanese_markers_are_conservative_structural_kinds`** [L119-124]: `def test_french_and_japanese_markers_are_conservative_structural_kinds(self)`
- **test `MultilingualHeuristicTests.test_running_text_is_not_a_heading`** [L126-134]: `def test_running_text_is_not_a_heading(self)`
- **test `MultilingualHeuristicTests.test_real_headings_are_kept`** [L136-145]: `def test_real_headings_are_kept(self)`
- **test `MultilingualHeuristicTests.test_japanese_size_heuristic_and_sentence_boundary_do_not_require_spaces`** [L147-152]: `def test_japanese_size_heuristic_and_sentence_boundary_do_not_require_spaces(self)`
- **class `LogicalNodeCoverageTests(unittest.TestCase)`** [L155-222]
- **test `LogicalNodeCoverageTests.test_distinct_kinds_classified_in_deterministic_order_without_loss`** [L156-201]: `def test_distinct_kinds_classified_in_deterministic_order_without_loss(self)`
- **test `LogicalNodeCoverageTests.test_document_reading_order_and_hierarchy_cross_pages`** [L203-222]: `def test_document_reading_order_and_hierarchy_cross_pages(self)`
- **class `SemanticUnitBoundaryTests(unittest.TestCase)`** [L225-277]
- **test `SemanticUnitBoundaryTests.test_structural_boundary_preferred_over_word_target`** [L226-247]: `def test_structural_boundary_preferred_over_word_target(self)`
- **test `SemanticUnitBoundaryTests.test_oversized_group_splits_at_strongest_internal_boundary`** [L249-269]: `def test_oversized_group_splits_at_strongest_internal_boundary(self)`
- **test `SemanticUnitBoundaryTests.test_invalid_unit_policy_rejected`** [L271-277]: `def test_invalid_unit_policy_rejected(self)`
- **class `UnresolvedReadingTests(unittest.TestCase)`** [L280-288]
- **test `UnresolvedReadingTests.test_unresolved_reading_has_no_nodes_or_units`** [L281-288]: `def test_unresolved_reading_has_no_nodes_or_units(self)`
- **class `LegacySchemaAcceptanceTests(unittest.TestCase)`** [L291-312]
- **test `LegacySchemaAcceptanceTests.test_legacy_schema1_artifact_validated_and_not_fabricated`** [L292-312]: `def test_legacy_schema1_artifact_validated_and_not_fabricated(self)`
- **class `NoteMarkTests(unittest.TestCase)`** [L315-337]
- **test `NoteMarkTests.test_a_decimal_ratio_or_page_reference_is_no_mark`** [L316-322]: `def test_a_decimal_ratio_or_page_reference_is_no_mark(self)`
- **test `NoteMarkTests.test_only_the_whole_label_is_stripped_from_a_note`** [L324-328]: `def test_only_the_whole_label_is_stripped_from_a_note(self)`
- **test `NoteMarkTests.test_a_word_changed_by_the_vision_review_leaves_its_line_in_place`** [L330-337]: `def test_a_word_changed_by_the_vision_review_leaves_its_line_in_place(self)`
- **class `PdfPathUnaffectedByEpubSchemaExtensionTests(unittest.TestCase)`** [L340-384] - audit/contracts/session_epub_digital_text_schema.md acceptance check:
- **test `PdfPathUnaffectedByEpubSchemaExtensionTests.test_pdf_digital_candidate_shape_and_geometry_unchanged`** [L346-366]: `def test_pdf_digital_candidate_shape_and_geometry_unchanged(self)`
- **test `PdfPathUnaffectedByEpubSchemaExtensionTests.test_unknown_source_kind_still_rejected`** [L368-384]: `def test_unknown_source_kind_still_rejected(self)`
- **class `PersistedSchema2ValidationTests(unittest.TestCase)`** [L387-415]
- **test `PersistedSchema2ValidationTests.test_hierarchy_policy_and_unit_node_link_tampering_is_rejected`** [L388-415]: `def test_hierarchy_policy_and_unit_node_link_tampering_is_rejected(self)`

