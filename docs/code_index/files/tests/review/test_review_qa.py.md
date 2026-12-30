# `tests/review/test_review_qa.py`

- Source: [tests/review/test_review_qa.py](../../../../../tests/review/test_review_qa.py)
- Kind: python
- Lines: 483

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 3, via unique basename)
- `from scholarly_translation.review.review_qa import ReviewQARequestError, build_candidate_comparison_request, build_chapter_qa_request, build_unit_review_request, run_candidate_comparison, run_chapter_qa, run_unit_review` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 4, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 1)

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

- `SOURCE`
- `TRANSLATION_ISSUE`
- `TRANSLATION_PASS`

## Classes and functions

- **function `_fake_generate`** [L19-25]: `def _fake_generate(text)`
- **function `_counting_generate`** [L28-38]: `def _counting_generate(text)`
- **class `UnitReviewTests(unittest.TestCase)`** [L41-251]
- **test `UnitReviewTests.test_policy_off_skips_without_calling_adapter`** [L42-51]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_non_risky_skips_without_calling_adapter`** [L53-59]: `def test_risk_based_non_risky_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_translation_notes_flag`** [L61-69]: `def test_risk_based_routes_on_translation_notes_flag(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_configured_risk_flag`** [L71-79]: `def test_risk_based_routes_on_configured_risk_flag(self)`
- **test `UnitReviewTests.test_policy_all_calls_even_without_risk`** [L81-89]: `def test_policy_all_calls_even_without_risk(self)`
- **test `UnitReviewTests.test_pass_without_invented_issues`** [L91-95]: `def test_pass_without_invented_issues(self)`
- **test `UnitReviewTests.test_revise_with_every_severity`** [L97-122]: `def test_revise_with_every_severity(self)`
- **test `UnitReviewTests.test_malformed_response_fails_closed`** [L124-129]: `def test_malformed_response_fails_closed(self)`
- **test `UnitReviewTests.test_each_issue_stands_alone_stray_text_drops_only_its_issue`** [L131-153]: `def test_each_issue_stands_alone_stray_text_drops_only_its_issue(self)`
- **test `UnitReviewTests.test_quoted_spans_are_grounded_and_stored_unwrapped`** [L155-168]: `def test_quoted_spans_are_grounded_and_stored_unwrapped(self)`
- **test `UnitReviewTests.test_ungrounded_or_no_op_issues_never_survive`** [L170-181]: `def test_ungrounded_or_no_op_issues_never_survive(self)`
- **test `UnitReviewTests.test_adapter_exception_is_bounded`** [L183-191]: `def test_adapter_exception_is_bounded(self)`
- **test `UnitReviewTests.test_ungrounded_span_fails_closed`** [L193-205]: `def test_ungrounded_span_fails_closed(self)`
- **test `UnitReviewTests.test_pass_verdict_with_issues_is_rejected`** [L207-218]: `def test_pass_verdict_with_issues_is_rejected(self)`
- **test `UnitReviewTests.test_none_with_trailing_content_is_rejected`** [L220-223]: `def test_none_with_trailing_content_is_rejected(self)`
- **test `UnitReviewTests.test_input_placeholder_text_is_not_cross_substituted`** [L225-239]: `def test_input_placeholder_text_is_not_cross_substituted(self)`
- **test `UnitReviewTests.test_invalid_policy_rejected`** [L241-243]: `def test_invalid_policy_rejected(self)`
- **test `UnitReviewTests.test_non_hebrew_translation_rejected`** [L245-247]: `def test_non_hebrew_translation_rejected(self)`
- **test `UnitReviewTests.test_malformed_risk_flags_rejected`** [L249-251]: `def test_malformed_risk_flags_rejected(self)`
- **class `CandidateComparisonTests(unittest.TestCase)`** [L254-352]
- **test `CandidateComparisonTests.test_requires_two_or_three_candidates`** [L255-261]: `def test_requires_two_or_three_candidates(self)`
- **test `CandidateComparisonTests.test_three_candidates_are_allowed`** [L263-276]: `def test_three_candidates_are_allowed(self)`
- **test `CandidateComparisonTests.test_winner_selected`** [L278-297]: `def test_winner_selected(self)`
- **test `CandidateComparisonTests.test_no_clear_winner_allowed`** [L299-315]: `def test_no_clear_winner_allowed(self)`
- **test `CandidateComparisonTests.test_unknown_winner_id_rejected`** [L317-333]: `def test_unknown_winner_id_rejected(self)`
- **test `CandidateComparisonTests.test_duplicate_candidate_assessment_rejected`** [L335-344]: `def test_duplicate_candidate_assessment_rejected(self)`
- **test `CandidateComparisonTests.test_duplicate_candidate_ids_rejected`** [L346-348]: `def test_duplicate_candidate_ids_rejected(self)`
- **test `CandidateComparisonTests.test_candidate_id_with_format_delimiter_is_rejected`** [L350-352]: `def test_candidate_id_with_format_delimiter_is_rejected(self)`
- **class `ChapterQATests(unittest.TestCase)`** [L355-479]
- **test `ChapterQATests.test_policy_off_skips_without_calling_adapter`** [L359-368]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `ChapterQATests.test_policy_on_pass`** [L370-378]: `def test_policy_on_pass(self)`
- **test `ChapterQATests.test_boundary_duplication_issue_with_local_correction`** [L380-399]: `def test_boundary_duplication_issue_with_local_correction(self)`
- **test `ChapterQATests.test_structured_output_contract_is_sent_to_adapter`** [L401-415]: `def test_structured_output_contract_is_sent_to_adapter(self)`
- **test `ChapterQATests.test_state_update_is_parsed_with_grounded_span`** [L417-430]: `def test_state_update_is_parsed_with_grounded_span(self)`
- **test `ChapterQATests.test_state_update_cannot_claim_established_certainty`** [L432-442]: `def test_state_update_cannot_claim_established_certainty(self)`
- **test `ChapterQATests.test_state_update_span_must_be_grounded_in_source`** [L444-453]: `def test_state_update_span_must_be_grounded_in_source(self)`
- **test `ChapterQATests.test_chapter_issue_keeps_grounded_issues_and_drops_the_rest`** [L455-469]: `def test_chapter_issue_keeps_grounded_issues_and_drops_the_rest(self)`
- **test `ChapterQATests.test_malformed_response_fails_closed`** [L471-475]: `def test_malformed_response_fails_closed(self)`
- **test `ChapterQATests.test_invalid_policy_rejected`** [L477-479]: `def test_invalid_policy_rejected(self)`

