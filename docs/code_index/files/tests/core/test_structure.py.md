# `tests/core/test_structure.py`

- Source: [tests/core/test_structure.py](../../../../../tests/core/test_structure.py)
- Kind: python
- Lines: 569

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure, check_continuity, validate_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 12, via unique basename)
- `from ocr_fixture import build_digital_plus_image_fixture, build_image_only_fixture, run_ocr_with, write_fake_tesseract` -> [tests/ocr_fixture.py](../ocr_fixture.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 46, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 135, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 316, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 498, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 509, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 537, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 552, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 7, 8)

### Standard library

- `copy` (lines 2)
- `json` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 3)
- `unittest` (lines 4)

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

- **function `_build_annotated_digital_fixture`** [L22-32]: `def _build_annotated_digital_fixture(path) -> None` - Original digital PDF with a footnote marker, citation and formula line.
- **function `_human_decision`** [L35-42]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_digital_candidate_for`** [L45-50]: `def _digital_candidate_for(document, page_id)`
- **class `DigitalToUnitsTests(unittest.TestCase)`** [L53-121]
- **test `DigitalToUnitsTests.test_digital_reading_with_human_decision_produces_units`** [L54-73]: `def test_digital_reading_with_human_decision_produces_units(self)`
- **test `DigitalToUnitsTests.test_footnote_citation_formula_lines_keep_exact_anchors`** [L75-94]: `def test_footnote_citation_formula_lines_keep_exact_anchors(self)`
- **test `DigitalToUnitsTests.test_model_actor_cannot_resolve`** [L96-107]: `def test_model_actor_cannot_resolve(self)`
- **test `DigitalToUnitsTests.test_stale_candidate_hash_rejected`** [L109-121]: `def test_stale_candidate_hash_rejected(self)`
- **class `OcrToUnitsTests(unittest.TestCase)`** [L124-175]
- **test `OcrToUnitsTests.test_real_ocr_producer_then_human_decision_produces_units`** [L125-147]: `def test_real_ocr_producer_then_human_decision_produces_units(self)`
- **test `OcrToUnitsTests.test_ambiguous_unreviewed_ocr_stays_unresolved_no_units`** [L149-161]: `def test_ambiguous_unreviewed_ocr_stays_unresolved_no_units(self)`
- **test `OcrToUnitsTests.test_engine_error_ocr_stays_unresolved_no_units`** [L163-175]: `def test_engine_error_ocr_stays_unresolved_no_units(self)`
- **class `OcrBundleRejectionTests(unittest.TestCase)`** [L178-233]
- **method `OcrBundleRejectionTests._document_and_bundle`** [L179-185]: `def _document_and_bundle(self, tmp_path: Path)`
- **test `OcrBundleRejectionTests.test_wrong_document_id_rejected`** [L187-193]: `def test_wrong_document_id_rejected(self)`
- **test `OcrBundleRejectionTests.test_wrong_base_extraction_hash_rejected`** [L195-201]: `def test_wrong_base_extraction_hash_rejected(self)`
- **test `OcrBundleRejectionTests.test_wrong_image_hash_format_rejected`** [L203-209]: `def test_wrong_image_hash_format_rejected(self)`
- **test `OcrBundleRejectionTests.test_mismatched_pdf_geometry_rejected`** [L211-217]: `def test_mismatched_pdf_geometry_rejected(self)`
- **test `OcrBundleRejectionTests.test_word_span_text_mismatch_rejected`** [L219-225]: `def test_word_span_text_mismatch_rejected(self)`
- **test `OcrBundleRejectionTests.test_inconsistent_pixel_to_pdf_mapping_rejected`** [L227-233]: `def test_inconsistent_pixel_to_pdf_mapping_rejected(self)`
- **class `CorrectionAndRevisionTests(unittest.TestCase)`** [L236-348]
- **test `CorrectionAndRevisionTests.test_merge_split_preserves_snapshots_and_unaffected_units`** [L237-303]: `def test_merge_split_preserves_snapshots_and_unaffected_units(self)`
- **test `CorrectionAndRevisionTests.test_changed_selected_reading_retains_prior_reading_version`** [L305-334]: `def test_changed_selected_reading_retains_prior_reading_version(self)`
- **test `CorrectionAndRevisionTests.test_previous_structure_lineage_mismatch_rejected`** [L336-348]: `def test_previous_structure_lineage_mismatch_rejected(self)`
- **class `ContinuityTests(unittest.TestCase)`** [L351-387]
- **test `ContinuityTests.test_omitted_and_duplicated_units_detected`** [L352-374]: `def test_omitted_and_duplicated_units_detected(self)`
- **test `ContinuityTests.test_invalid_user_boundaries_rejected_not_repaired`** [L376-387]: `def test_invalid_user_boundaries_rejected_not_repaired(self)`
- **class `PersistedConsumerTests(unittest.TestCase)`** [L390-406]
- **test `PersistedConsumerTests.test_corrupted_persisted_structure_rejected`** [L391-406]: `def test_corrupted_persisted_structure_rejected(self)`
- **class `ReviewSequenceTests(unittest.TestCase)`** [L409-427]
- **test `ReviewSequenceTests.test_unresolved_then_decision_then_revision`** [L410-427]: `def test_unresolved_then_decision_then_revision(self)`
- **class `StructureContractRegressionTests(unittest.TestCase)`** [L430-503]
- **method `StructureContractRegressionTests.setUp`** [L431-441]: `def setUp(self)`
- **test `StructureContractRegressionTests.test_negative_persisted_contract_matrix`** [L443-467]: `def test_negative_persisted_contract_matrix(self)`
- **test `StructureContractRegressionTests.test_previous_replay_and_history_use_same_validation`** [L469-489]: `def test_previous_replay_and_history_use_same_validation(self)`
- **test `StructureContractRegressionTests.test_invalid_boundary_gap_and_unresolved_override_rejected`** [L491-495]: `def test_invalid_boundary_gap_and_unresolved_override_rejected(self)`
- **test `StructureContractRegressionTests.test_derived_records_do_not_alias_evidence`** [L497-503]: `def test_derived_records_do_not_alias_evidence(self)`
- **class `OcrEvidenceRegressionTests(unittest.TestCase)`** [L506-565]
- **test `OcrEvidenceRegressionTests.test_coverage_mapping_and_stale_decision`** [L508-534]: `def test_coverage_mapping_and_stale_decision(self)`
- **test `OcrEvidenceRegressionTests.test_low_confidence_and_engine_provenance_survive`** [L536-549]: `def test_low_confidence_and_engine_provenance_survive(self)`
- **test `OcrEvidenceRegressionTests.test_render_error_is_retained_and_never_selectable`** [L551-565]: `def test_render_error_is_retained_and_never_selectable(self)`

