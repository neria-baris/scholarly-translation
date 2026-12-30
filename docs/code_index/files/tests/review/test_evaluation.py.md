# `tests/review/test_evaluation.py`

- Source: [tests/review/test_evaluation.py](../../../../../tests/review/test_evaluation.py)
- Kind: python
- Lines: 391

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import main` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 6, via unique basename)
- `from scholarly_translation.review.evaluation import STAGE, SCHEMA_VERSION, EvaluationError, build_report, validate_manifest` -> [scholarly_translation/review/evaluation.py](../../scholarly_translation/review/evaluation.py.md) (line 7, via unique basename)
- `from scholarly_translation.core.source_reading import text_hash` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 14, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 1)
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

- **function `_approval`** [L17-18]: `def _approval(text, actor='expert@example.org', reason='verified against approved source PDF')`
- **function `_annotation`** [L21-27]: `def _annotation(annotation_id, error_type='omission', severity='critical', start=0, end=4, reviewer_verdict='true_positive', actor='reviewer@example.org')`
- **function `_arm`** [L30-48]: `def _arm(arm_id, provider='mock', model='mock-translation-1', prompt_version='v1', context_policy='none', critic_enabled=False, pages=1.0, observed_cost_usd=0.01, list_estimated_cost_usd=0.02, latency_seconds=2.0, correction_minutes=3.0, expert_reviewed=True, annotations=None, glossary_hash='b' * 64)`
- **function `_unit`** [L51-67]: `def _unit(unit_id, language='en', genre='philosophy', ocr_level='digital', text=None, reference=None, arms=None, document_id='doc-1', pdf_hash='a' * 64, reading_id=None, reading_version=1, start=0, source_word_count=None)`
- **function `_manifest`** [L70-71]: `def _manifest(units)`
- **class `BuildReportTests(unittest.TestCase)`** [L74-233]
- **test `BuildReportTests.test_valid_manifest_is_preliminary_below_threshold`** [L75-81]: `def test_valid_manifest_is_preliminary_below_threshold(self)`
- **test `BuildReportTests.test_language_genre_ocr_grouping_counts`** [L83-92]: `def test_language_genre_ocr_grouping_counts(self)`
- **test `BuildReportTests.test_critical_errors_per_1000_source_words`** [L94-100]: `def test_critical_errors_per_1000_source_words(self)`
- **test `BuildReportTests.test_minutes_and_cost_per_page`** [L102-109]: `def test_minutes_and_cost_per_page(self)`
- **test `BuildReportTests.test_latency_percentiles`** [L111-119]: `def test_latency_percentiles(self)`
- **test `BuildReportTests.test_reviewer_true_false_positive_counts`** [L121-133]: `def test_reviewer_true_false_positive_counts(self)`
- **test `BuildReportTests.test_false_positive_is_not_counted_as_translation_error`** [L135-139]: `def test_false_positive_is_not_counted_as_translation_error(self)`
- **test `BuildReportTests.test_direct_expert_error_counts_without_critic_verdict`** [L141-146]: `def test_direct_expert_error_counts_without_critic_verdict(self)`
- **test `BuildReportTests.test_unconfirmed_flag_keeps_report_preliminary`** [L148-152]: `def test_unconfirmed_flag_keeps_report_preliminary(self)`
- **test `BuildReportTests.test_japanese_uses_approved_word_count_not_whitespace`** [L154-158]: `def test_japanese_uses_approved_word_count_not_whitespace(self)`
- **test `BuildReportTests.test_expert_reviewed_with_no_findings_reports_zero_rate`** [L160-164]: `def test_expert_reviewed_with_no_findings_reports_zero_rate(self)`
- **test `BuildReportTests.test_unreviewed_arm_leaves_critical_rate_unknown`** [L166-171]: `def test_unreviewed_arm_leaves_critical_rate_unknown(self)`
- **test `BuildReportTests.test_paired_context_and_critic_missingness`** [L173-186]: `def test_paired_context_and_critic_missingness(self)`
- **test `BuildReportTests.test_paired_comparison_reports_measured_deltas`** [L188-196]: `def test_paired_comparison_reports_measured_deltas(self)`
- **test `BuildReportTests.test_sample_threshold_met_with_full_paired_evidence`** [L198-214]: `def test_sample_threshold_met_with_full_paired_evidence(self)`
- **test `BuildReportTests.test_many_arms_cannot_inflate_unique_approved_segments`** [L216-226]: `def test_many_arms_cannot_inflate_unique_approved_segments(self)`
- **test `BuildReportTests.test_partly_reviewed_unit_does_not_count_as_approved`** [L228-233]: `def test_partly_reviewed_unit_does_not_count_as_approved(self)`
- **class `ValidateManifestTests(unittest.TestCase)`** [L236-358]
- **test `ValidateManifestTests.test_source_approval_hash_mismatch_rejected`** [L237-241]: `def test_source_approval_hash_mismatch_rejected(self)`
- **test `ValidateManifestTests.test_reference_without_hebrew_script_rejected`** [L243-245]: `def test_reference_without_hebrew_script_rejected(self)`
- **test `ValidateManifestTests.test_non_human_actor_rejected`** [L247-251]: `def test_non_human_actor_rejected(self)`
- **test `ValidateManifestTests.test_unsupported_language_rejected`** [L253-255]: `def test_unsupported_language_rejected(self)`
- **test `ValidateManifestTests.test_invalid_ocr_level_rejected`** [L257-259]: `def test_invalid_ocr_level_rejected(self)`
- **test `ValidateManifestTests.test_empty_genre_rejected`** [L261-263]: `def test_empty_genre_rejected(self)`
- **test `ValidateManifestTests.test_duplicate_unit_id_rejected`** [L265-267]: `def test_duplicate_unit_id_rejected(self)`
- **test `ValidateManifestTests.test_renamed_duplicate_source_span_rejected`** [L269-273]: `def test_renamed_duplicate_source_span_rejected(self)`
- **test `ValidateManifestTests.test_adjacent_source_spans_count_separately`** [L275-279]: `def test_adjacent_source_spans_count_separately(self)`
- **test `ValidateManifestTests.test_duplicate_annotation_id_rejected`** [L281-287]: `def test_duplicate_annotation_id_rejected(self)`
- **test `ValidateManifestTests.test_duplicate_arm_id_within_unit_rejected`** [L289-292]: `def test_duplicate_arm_id_within_unit_rejected(self)`
- **test `ValidateManifestTests.test_inconsistent_arm_signature_rejected`** [L294-298]: `def test_inconsistent_arm_signature_rejected(self)`
- **test `ValidateManifestTests.test_stale_pdf_hash_rejected`** [L300-304]: `def test_stale_pdf_hash_rejected(self)`
- **test `ValidateManifestTests.test_nonfinite_cost_rejected`** [L306-309]: `def test_nonfinite_cost_rejected(self)`
- **test `ValidateManifestTests.test_annotation_span_out_of_bounds_rejected`** [L311-314]: `def test_annotation_span_out_of_bounds_rejected(self)`
- **test `ValidateManifestTests.test_annotations_require_expert_reviewed`** [L316-319]: `def test_annotations_require_expert_reviewed(self)`
- **test `ValidateManifestTests.test_expert_review_must_match_draft_hash`** [L321-325]: `def test_expert_review_must_match_draft_hash(self)`
- **test `ValidateManifestTests.test_mismatched_glossary_between_arms_rejected`** [L327-330]: `def test_mismatched_glossary_between_arms_rejected(self)`
- **test `ValidateManifestTests.test_unexpected_manifest_field_rejected`** [L332-336]: `def test_unexpected_manifest_field_rejected(self)`
- **test `ValidateManifestTests.test_source_text_length_must_match_span_rejected`** [L338-342]: `def test_source_text_length_must_match_span_rejected(self)`
- **test `ValidateManifestTests.test_bad_word_count_rejected`** [L344-348]: `def test_bad_word_count_rejected(self)`
- **test `ValidateManifestTests.test_unhashable_category_rejected_cleanly`** [L350-353]: `def test_unhashable_category_rejected_cleanly(self)`
- **test `ValidateManifestTests.test_unit_without_arms_rejected`** [L355-358]: `def test_unit_without_arms_rejected(self)`
- **class `EvaluatePilotCliTests(unittest.TestCase)`** [L361-387]
- **test `EvaluatePilotCliTests.test_cli_writes_report_once_and_refuses_overwrite`** [L362-377]: `def test_cli_writes_report_once_and_refuses_overwrite(self)`
- **test `EvaluatePilotCliTests.test_cli_rejects_invalid_manifest`** [L379-387]: `def test_cli_rejects_invalid_manifest(self)`

