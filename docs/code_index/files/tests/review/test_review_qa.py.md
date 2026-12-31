# `tests/review/test_review_qa.py`

- Source: [tests/review/test_review_qa.py](../../../../../tests/review/test_review_qa.py)
- Kind: python
- Lines: 427

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 3, via unique basename)
- `from scholarly_translation.review.review_qa import ReviewQARequestError, build_chapter_qa_request, build_unit_review_request, ground_span, run_chapter_qa, run_unit_review` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 4, via unique basename)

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

- **function `_fake_generate`** [L18-24]: `def _fake_generate(text)`
- **function `_counting_generate`** [L27-37]: `def _counting_generate(text)`
- **class `UnitReviewTests(unittest.TestCase)`** [L40-296]
- **test `UnitReviewTests.test_policy_off_skips_without_calling_adapter`** [L41-50]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_non_risky_skips_without_calling_adapter`** [L52-58]: `def test_risk_based_non_risky_skips_without_calling_adapter(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_translation_notes_flag`** [L60-68]: `def test_risk_based_routes_on_translation_notes_flag(self)`
- **test `UnitReviewTests.test_risk_based_routes_on_configured_risk_flag`** [L70-78]: `def test_risk_based_routes_on_configured_risk_flag(self)`
- **test `UnitReviewTests.test_policy_all_calls_even_without_risk`** [L80-88]: `def test_policy_all_calls_even_without_risk(self)`
- **test `UnitReviewTests.test_pass_without_invented_issues`** [L90-94]: `def test_pass_without_invented_issues(self)`
- **test `UnitReviewTests.test_revise_with_every_severity`** [L96-121]: `def test_revise_with_every_severity(self)`
- **test `UnitReviewTests.test_malformed_response_fails_closed`** [L123-128]: `def test_malformed_response_fails_closed(self)`
- **test `UnitReviewTests.test_each_issue_stands_alone_stray_text_drops_only_its_issue`** [L130-152]: `def test_each_issue_stands_alone_stray_text_drops_only_its_issue(self)`
- **test `UnitReviewTests.test_malformed_issue_drops_only_itself`** [L154-162]: `def test_malformed_issue_drops_only_itself(self)`
- **test `UnitReviewTests.test_empty_last_field_does_not_swallow_the_next_issue`** [L164-173]: `def test_empty_last_field_does_not_swallow_the_next_issue(self)`
- **test `UnitReviewTests.test_quoted_spans_are_grounded_and_stored_unwrapped`** [L175-188]: `def test_quoted_spans_are_grounded_and_stored_unwrapped(self)`
- **test `UnitReviewTests.test_span_cited_with_other_line_breaks_case_or_an_ellipsis`** [L190-197]: `def test_span_cited_with_other_line_breaks_case_or_an_ellipsis(self)`
- **test `UnitReviewTests.test_a_word_broken_at_the_end_of_a_pdf_line_is_found_as_cited`** [L199-205]: `def test_a_word_broken_at_the_end_of_a_pdf_line_is_found_as_cited(self)`
- **test `UnitReviewTests.test_repeating_a_loosely_cited_span_is_no_correction`** [L207-213]: `def test_repeating_a_loosely_cited_span_is_no_correction(self)`
- **test `UnitReviewTests.test_ungrounded_or_no_op_issues_never_survive`** [L215-226]: `def test_ungrounded_or_no_op_issues_never_survive(self)`
- **test `UnitReviewTests.test_adapter_exception_is_bounded`** [L228-236]: `def test_adapter_exception_is_bounded(self)`
- **test `UnitReviewTests.test_ungrounded_span_fails_closed`** [L238-250]: `def test_ungrounded_span_fails_closed(self)`
- **test `UnitReviewTests.test_pass_verdict_with_issues_is_rejected`** [L252-263]: `def test_pass_verdict_with_issues_is_rejected(self)`
- **test `UnitReviewTests.test_none_with_trailing_content_is_rejected`** [L265-268]: `def test_none_with_trailing_content_is_rejected(self)`
- **test `UnitReviewTests.test_input_placeholder_text_is_not_cross_substituted`** [L270-284]: `def test_input_placeholder_text_is_not_cross_substituted(self)`
- **test `UnitReviewTests.test_invalid_policy_rejected`** [L286-288]: `def test_invalid_policy_rejected(self)`
- **test `UnitReviewTests.test_non_hebrew_translation_rejected`** [L290-292]: `def test_non_hebrew_translation_rejected(self)`
- **test `UnitReviewTests.test_malformed_risk_flags_rejected`** [L294-296]: `def test_malformed_risk_flags_rejected(self)`
- **class `ChapterQATests(unittest.TestCase)`** [L299-423]
- **test `ChapterQATests.test_policy_off_skips_without_calling_adapter`** [L303-312]: `def test_policy_off_skips_without_calling_adapter(self)`
- **test `ChapterQATests.test_policy_on_pass`** [L314-322]: `def test_policy_on_pass(self)`
- **test `ChapterQATests.test_boundary_duplication_issue_with_local_correction`** [L324-343]: `def test_boundary_duplication_issue_with_local_correction(self)`
- **test `ChapterQATests.test_structured_output_contract_is_sent_to_adapter`** [L345-359]: `def test_structured_output_contract_is_sent_to_adapter(self)`
- **test `ChapterQATests.test_state_update_is_parsed_with_grounded_span`** [L361-374]: `def test_state_update_is_parsed_with_grounded_span(self)`
- **test `ChapterQATests.test_state_update_cannot_claim_established_certainty`** [L376-386]: `def test_state_update_cannot_claim_established_certainty(self)`
- **test `ChapterQATests.test_state_update_span_must_be_grounded_in_source`** [L388-397]: `def test_state_update_span_must_be_grounded_in_source(self)`
- **test `ChapterQATests.test_chapter_issue_keeps_grounded_issues_and_drops_the_rest`** [L399-413]: `def test_chapter_issue_keeps_grounded_issues_and_drops_the_rest(self)`
- **test `ChapterQATests.test_malformed_response_fails_closed`** [L415-419]: `def test_malformed_response_fails_closed(self)`
- **test `ChapterQATests.test_invalid_policy_rejected`** [L421-423]: `def test_invalid_policy_rejected(self)`

