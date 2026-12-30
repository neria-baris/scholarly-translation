# `tests/core/test_structure.py`

- Source: [tests/core/test_structure.py](../../../../../tests/core/test_structure.py)
- Kind: python
- Lines: 623

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import __main__` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 12, via unique basename)
- `from scholarly_translation.sources.ocr import run_ocr` -> [scholarly_translation/sources/ocr.py](../../scholarly_translation/sources/ocr.py.md) (line 13, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure, check_continuity, validate_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 16, via unique basename)
- `from scholarly_translation.core.store import save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 17, via unique basename)
- `from ocr_fixture import build_digital_plus_image_fixture, build_image_only_fixture, write_fake_tesseract` -> [tests/ocr_fixture.py](../ocr_fixture.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 50, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 140, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 325, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 552, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 563, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 591, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 606, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 9, 10)

### Standard library

- `contextlib` (lines 3)
- `copy` (lines 2)
- `io` (lines 4)
- `json` (lines 1)
- `pathlib` (lines 7)
- `tempfile` (lines 5)
- `unittest` (lines 6)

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

- **function `_build_annotated_digital_fixture`** [L26-36]: `def _build_annotated_digital_fixture(path) -> None` - Original digital PDF with a footnote marker, citation and formula line.
- **function `_human_decision`** [L39-46]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_digital_candidate_for`** [L49-54]: `def _digital_candidate_for(document, page_id)`
- **class `DigitalToUnitsTests(unittest.TestCase)`** [L57-125]
- **test `DigitalToUnitsTests.test_digital_reading_with_human_decision_produces_units`** [L58-77]: `def test_digital_reading_with_human_decision_produces_units(self)`
- **test `DigitalToUnitsTests.test_footnote_citation_formula_lines_keep_exact_anchors`** [L79-98]: `def test_footnote_citation_formula_lines_keep_exact_anchors(self)`
- **test `DigitalToUnitsTests.test_model_actor_cannot_resolve`** [L100-111]: `def test_model_actor_cannot_resolve(self)`
- **test `DigitalToUnitsTests.test_stale_candidate_hash_rejected`** [L113-125]: `def test_stale_candidate_hash_rejected(self)`
- **class `OcrToUnitsTests(unittest.TestCase)`** [L128-182]
- **test `OcrToUnitsTests.test_real_ocr_producer_then_human_decision_produces_units`** [L129-152]: `def test_real_ocr_producer_then_human_decision_produces_units(self)`
- **test `OcrToUnitsTests.test_ambiguous_unreviewed_ocr_stays_unresolved_no_units`** [L154-167]: `def test_ambiguous_unreviewed_ocr_stays_unresolved_no_units(self)`
- **test `OcrToUnitsTests.test_engine_error_ocr_stays_unresolved_no_units`** [L169-182]: `def test_engine_error_ocr_stays_unresolved_no_units(self)`
- **class `OcrBundleRejectionTests(unittest.TestCase)`** [L185-241]
- **method `OcrBundleRejectionTests._document_and_bundle`** [L186-193]: `def _document_and_bundle(self, tmp_path: Path)`
- **test `OcrBundleRejectionTests.test_wrong_document_id_rejected`** [L195-201]: `def test_wrong_document_id_rejected(self)`
- **test `OcrBundleRejectionTests.test_wrong_base_extraction_hash_rejected`** [L203-209]: `def test_wrong_base_extraction_hash_rejected(self)`
- **test `OcrBundleRejectionTests.test_wrong_image_hash_format_rejected`** [L211-217]: `def test_wrong_image_hash_format_rejected(self)`
- **test `OcrBundleRejectionTests.test_mismatched_pdf_geometry_rejected`** [L219-225]: `def test_mismatched_pdf_geometry_rejected(self)`
- **test `OcrBundleRejectionTests.test_word_span_text_mismatch_rejected`** [L227-233]: `def test_word_span_text_mismatch_rejected(self)`
- **test `OcrBundleRejectionTests.test_inconsistent_pixel_to_pdf_mapping_rejected`** [L235-241]: `def test_inconsistent_pixel_to_pdf_mapping_rejected(self)`
- **class `CorrectionAndRevisionTests(unittest.TestCase)`** [L244-357]
- **test `CorrectionAndRevisionTests.test_merge_split_preserves_snapshots_and_unaffected_units`** [L245-311]: `def test_merge_split_preserves_snapshots_and_unaffected_units(self)`
- **test `CorrectionAndRevisionTests.test_changed_selected_reading_retains_prior_reading_version`** [L313-343]: `def test_changed_selected_reading_retains_prior_reading_version(self)`
- **test `CorrectionAndRevisionTests.test_previous_structure_lineage_mismatch_rejected`** [L345-357]: `def test_previous_structure_lineage_mismatch_rejected(self)`
- **class `ContinuityTests(unittest.TestCase)`** [L360-396]
- **test `ContinuityTests.test_omitted_and_duplicated_units_detected`** [L361-383]: `def test_omitted_and_duplicated_units_detected(self)`
- **test `ContinuityTests.test_invalid_user_boundaries_rejected_not_repaired`** [L385-396]: `def test_invalid_user_boundaries_rejected_not_repaired(self)`
- **class `PersistedConsumerTests(unittest.TestCase)`** [L399-415]
- **test `PersistedConsumerTests.test_corrupted_persisted_structure_rejected`** [L400-415]: `def test_corrupted_persisted_structure_rejected(self)`
- **class `CliDemonstrationTests(unittest.TestCase)`** [L418-461]
- **test `CliDemonstrationTests.test_cli_unresolved_then_decision_then_revision_and_inspect`** [L419-461]: `def test_cli_unresolved_then_decision_then_revision_and_inspect(self)`
- **class `StructureContractRegressionTests(unittest.TestCase)`** [L464-557]
- **method `StructureContractRegressionTests.setUp`** [L465-475]: `def setUp(self)`
- **test `StructureContractRegressionTests.test_negative_persisted_contract_matrix`** [L477-501]: `def test_negative_persisted_contract_matrix(self)`
- **test `StructureContractRegressionTests.test_previous_replay_and_history_use_same_validation`** [L503-523]: `def test_previous_replay_and_history_use_same_validation(self)`
- **test `StructureContractRegressionTests.test_invalid_boundary_gap_and_unresolved_override_rejected`** [L525-529]: `def test_invalid_boundary_gap_and_unresolved_override_rejected(self)`
- **test `StructureContractRegressionTests.test_cli_duplicate_json_malformed_consumer_and_source_overwrite`** [L531-549]: `def test_cli_duplicate_json_malformed_consumer_and_source_overwrite(self)`
- **test `StructureContractRegressionTests.test_derived_records_do_not_alias_evidence`** [L551-557]: `def test_derived_records_do_not_alias_evidence(self)`
- **class `OcrEvidenceRegressionTests(unittest.TestCase)`** [L560-619]
- **test `OcrEvidenceRegressionTests.test_coverage_mapping_and_stale_decision`** [L562-588]: `def test_coverage_mapping_and_stale_decision(self)`
- **test `OcrEvidenceRegressionTests.test_low_confidence_and_engine_provenance_survive`** [L590-603]: `def test_low_confidence_and_engine_provenance_survive(self)`
- **test `OcrEvidenceRegressionTests.test_render_error_is_retained_and_never_selectable`** [L605-619]: `def test_render_error_is_retained_and_never_selectable(self)`

