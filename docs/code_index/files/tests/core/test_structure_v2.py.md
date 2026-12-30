# `tests/core/test_structure_v2.py`

- Source: [tests/core/test_structure_v2.py](../../../../../tests/core/test_structure_v2.py)
- Kind: python
- Lines: 353

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 9, via unique basename)
- `from scholarly_translation.core.document_structure import classify_line, _split_oversized, _word_count` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.segmentation import _build_structure_v1, build_structure, check_continuity, validate_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 28, via unique basename) (inside a function)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 303, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 316, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 6, 7)

### Standard library

- `copy` (lines 1)
- `hashlib` (lines 304)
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

- **function `_human_decision`** [L17-24]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_digital_candidate_for`** [L27-32]: `def _digital_candidate_for(document, page_id)`
- **function `_build_lines_fixture`** [L35-44]: `def _build_lines_fixture(path, lines) -> None`
- **function `_build_pages_fixture`** [L47-57]: `def _build_pages_fixture(path, pages) -> None`
- **function `_extract_and_resolve`** [L60-69]: `def _extract_and_resolve(lines)`
- **class `ParagraphReconstructionTests(unittest.TestCase)`** [L72-98]
- **test `ParagraphReconstructionTests.test_wrapped_lines_merge_into_one_paragraph_node_with_exact_span`** [L73-88]: `def test_wrapped_lines_merge_into_one_paragraph_node_with_exact_span(self)`
- **test `ParagraphReconstructionTests.test_sentence_final_line_does_not_merge_with_next_paragraph`** [L90-98]: `def test_sentence_final_line_does_not_merge_with_next_paragraph(self)`
- **class `MultilingualHeuristicTests(unittest.TestCase)`** [L101-114]
- **test `MultilingualHeuristicTests.test_french_and_japanese_markers_are_conservative_structural_kinds`** [L102-107]: `def test_french_and_japanese_markers_are_conservative_structural_kinds(self)`
- **test `MultilingualHeuristicTests.test_japanese_size_heuristic_and_sentence_boundary_do_not_require_spaces`** [L109-114]: `def test_japanese_size_heuristic_and_sentence_boundary_do_not_require_spaces(self)`
- **class `LogicalNodeCoverageTests(unittest.TestCase)`** [L117-184]
- **test `LogicalNodeCoverageTests.test_distinct_kinds_classified_in_deterministic_order_without_loss`** [L118-163]: `def test_distinct_kinds_classified_in_deterministic_order_without_loss(self)`
- **test `LogicalNodeCoverageTests.test_document_reading_order_and_hierarchy_cross_pages`** [L165-184]: `def test_document_reading_order_and_hierarchy_cross_pages(self)`
- **class `SemanticUnitBoundaryTests(unittest.TestCase)`** [L187-239]
- **test `SemanticUnitBoundaryTests.test_structural_boundary_preferred_over_word_target`** [L188-209]: `def test_structural_boundary_preferred_over_word_target(self)`
- **test `SemanticUnitBoundaryTests.test_oversized_group_splits_at_strongest_internal_boundary`** [L211-231]: `def test_oversized_group_splits_at_strongest_internal_boundary(self)`
- **test `SemanticUnitBoundaryTests.test_invalid_unit_policy_rejected`** [L233-239]: `def test_invalid_unit_policy_rejected(self)`
- **class `UnresolvedReadingTests(unittest.TestCase)`** [L242-250]
- **test `UnresolvedReadingTests.test_unresolved_reading_has_no_nodes_or_units`** [L243-250]: `def test_unresolved_reading_has_no_nodes_or_units(self)`
- **class `LegacySchemaAcceptanceTests(unittest.TestCase)`** [L253-271]
- **test `LegacySchemaAcceptanceTests.test_legacy_schema1_artifact_validated_and_not_fabricated`** [L254-271]: `def test_legacy_schema1_artifact_validated_and_not_fabricated(self)`
- **class `PdfPathUnaffectedByEpubSchemaExtensionTests(unittest.TestCase)`** [L274-318] - audit/contracts/session_epub_digital_text_schema.md acceptance check:
- **test `PdfPathUnaffectedByEpubSchemaExtensionTests.test_pdf_digital_candidate_shape_and_geometry_unchanged`** [L280-300]: `def test_pdf_digital_candidate_shape_and_geometry_unchanged(self)`
- **test `PdfPathUnaffectedByEpubSchemaExtensionTests.test_unknown_source_kind_still_rejected`** [L302-318]: `def test_unknown_source_kind_still_rejected(self)`
- **class `PersistedSchema2ValidationTests(unittest.TestCase)`** [L321-349]
- **test `PersistedSchema2ValidationTests.test_hierarchy_policy_and_unit_node_link_tampering_is_rejected`** [L322-349]: `def test_hierarchy_policy_and_unit_node_link_tampering_is_rejected(self)`

