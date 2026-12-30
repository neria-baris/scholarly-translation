# `tests/review/test_review_qa.py`

- Source: [tests/review/test_review_qa.py](../../../../../tests/review/test_review_qa.py)
- Kind: python
- Lines: 504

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
- **class `UnitReviewTests(unittest.TestCase)`** [L41-272]
- **test `UnitReviewTests.test_policy_off_skips_without_calling_adapter`** [L42-51]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_non_risky_skips_without_calling_adapter`** [L53-59]: `def test_risk_based_non_risky_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_translation_notes_flag`** [L61-69]: `def test_risk_based_routes_on_translation_notes_flag(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_configured_risk_flag`** [L71-79]: `def test_risk_based_routes_on_configured_risk_flag(self)`
- **test `UnitReviewTests.test_policy_all_calls_even_without_risk`** [L81-89]: `def test_policy_all_calls_even_without_risk(self)`
- **test `UnitReviewTests.test_pass_without_invented_issues`** [L91-95]: `def test_pass_without_invented_issues(self)`
- **test `UnitReviewTests.test_revise_with_every_severity`** [L97-122]: `def test_revise_with_every_severity(self)`
- **test `UnitReviewTests.test_malformed_response_fails_closed`** [L124-129]: `def test_malformed_response_fails_closed(self)`
- **test `UnitReviewTests.test_each_issue_stands_alone_stray_text_drops_only_its_issue`** [L131-153]: `def test_each_issue_stands_alone_stray_text_drops_only_its_issue(self)`
- **test `UnitReviewTests.test_malformed_issue_drops_only_itself`** [L155-163]: `def test_malformed_issue_drops_only_itself(self)`
- **test `UnitReviewTests.test_empty_last_field_does_not_swallow_the_next_issue`** [L165-174]: `def test_empty_last_field_does_not_swallow_the_next_issue(self)`
- **test `UnitReviewTests.test_quoted_spans_are_grounded_and_stored_unwrapped`** [L176-189]: `def test_quoted_spans_are_grounded_and_stored_unwrapped(self)`
- **test `UnitReviewTests.test_ungrounded_or_no_op_issues_never_survive`** [L191-202]: `def test_ungrounded_or_no_op_issues_never_survive(self)`
- **test `UnitReviewTests.test_adapter_exception_is_bounded`** [L204-212]: `def test_adapter_exception_is_bounded(self)`
- **test `UnitReviewTests.test_ungrounded_span_fails_closed`** [L214-226]: `def test_ungrounded_span_fails_closed(self)`
- **test `UnitReviewTests.test_pass_verdict_with_issues_is_rejected`** [L228-239]: `def test_pass_verdict_with_issues_is_rejected(self)`
- **test `UnitReviewTests.test_none_with_trailing_content_is_rejected`** [L241-244]: `def test_none_with_trailing_content_is_rejected(self)`
- **test `UnitReviewTests.test_input_placeholder_text_is_not_cross_substituted`** [L246-260]: `def test_input_placeholder_text_is_not_cross_substituted(self)`
- **test `UnitReviewTests.test_invalid_policy_rejected`** [L262-264]: `def test_invalid_policy_rejected(self)`
- **test `UnitReviewTests.test_non_hebrew_translation_rejected`** [L266-268]: `def test_non_hebrew_translation_rejected(self)`
- **test `UnitReviewTests.test_malformed_risk_flags_rejected`** [L270-272]: `def test_malformed_risk_flags_rejected(self)`
- **class `CandidateComparisonTests(unittest.TestCase)`** [L275-373]
- **test `CandidateComparisonTests.test_requires_two_or_three_candidates`** [L276-282]: `def test_requires_two_or_three_candidates(self)`
- **test `CandidateComparisonTests.test_three_candidates_are_allowed`** [L284-297]: `def test_three_candidates_are_allowed(self)`
- **test `CandidateComparisonTests.test_winner_selected`** [L299-318]: `def test_winner_selected(self)`
- **test `CandidateComparisonTests.test_no_clear_winner_allowed`** [L320-336]: `def test_no_clear_winner_allowed(self)`
- **test `CandidateComparisonTests.test_unknown_winner_id_rejected`** [L338-354]: `def test_unknown_winner_id_rejected(self)`
- **test `CandidateComparisonTests.test_duplicate_candidate_assessment_rejected`** [L356-365]: `def test_duplicate_candidate_assessment_rejected(self)`
- **test `CandidateComparisonTests.test_duplicate_candidate_ids_rejected`** [L367-369]: `def test_duplicate_candidate_ids_rejected(self)`
- **test `CandidateComparisonTests.test_candidate_id_with_format_delimiter_is_rejected`** [L371-373]: `def test_candidate_id_with_format_delimiter_is_rejected(self)`
- **class `ChapterQATests(unittest.TestCase)`** [L376-500]
- **test `ChapterQATests.test_policy_off_skips_without_calling_adapter`** [L380-389]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `ChapterQATests.test_policy_on_pass`** [L391-399]: `def test_policy_on_pass(self)`
- **test `ChapterQATests.test_boundary_duplication_issue_with_local_correction`** [L401-420]: `def test_boundary_duplication_issue_with_local_correction(self)`
- **test `ChapterQATests.test_structured_output_contract_is_sent_to_adapter`** [L422-436]: `def test_structured_output_contract_is_sent_to_adapter(self)`
- **test `ChapterQATests.test_state_update_is_parsed_with_grounded_span`** [L438-451]: `def test_state_update_is_parsed_with_grounded_span(self)`
- **test `ChapterQATests.test_state_update_cannot_claim_established_certainty`** [L453-463]: `def test_state_update_cannot_claim_established_certainty(self)`
- **test `ChapterQATests.test_state_update_span_must_be_grounded_in_source`** [L465-474]: `def test_state_update_span_must_be_grounded_in_source(self)`
- **test `ChapterQATests.test_chapter_issue_keeps_grounded_issues_and_drops_the_rest`** [L476-490]: `def test_chapter_issue_keeps_grounded_issues_and_drops_the_rest(self)`
- **test `ChapterQATests.test_malformed_response_fails_closed`** [L492-496]: `def test_malformed_response_fails_closed(self)`
- **test `ChapterQATests.test_invalid_policy_rejected`** [L498-500]: `def test_invalid_policy_rejected(self)`

