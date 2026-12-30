# `tests/translate/test_translation.py`

- Source: [tests/translate/test_translation.py](../../../../../tests/translate/test_translation.py)
- Kind: python
- Lines: 675

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate.glossary import new_store, propose_rule, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import MockTextGenerationAdapter, OpenAIConfigurationError, OpenAITextGenerationAdapter, RequestValidationError, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 17, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 24, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 25, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 26, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings, fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 27, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 28, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudget, TranslationBudgetError, TranslationRequestError, build_translation_request, compute_cache_key, run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 29, via unique basename)
- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 511, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 10, 11)

### Standard library

- `copy` (lines 1)
- `dataclasses` (lines 6)
- `hashlib` (lines 2)
- `pathlib` (lines 7)
- `tempfile` (lines 3)
- `types` (lines 8)
- `unittest` (lines 4, 5)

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

- **function `_human_decision`** [L39-43]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure_for_lines`** [L46-61]: `def _build_structure_for_lines(tmp_path, lines, language, unit_policy=None)`
- **function `_synthetic_source_structure`** [L64-91]: `def _synthetic_source_structure(tmp_path, language, text)` - A declared synthetic PDF envelope; source text is fixture data.
- **function `_approved_glossary`** [L94-103]: `def _approved_glossary(structure, unit, term, target_term, loaded=False, store=None)`
- **class `ContextAndCacheKeyTests(unittest.TestCase)`** [L106-170]
- **method `ContextAndCacheKeyTests.setUp`** [L107-118]: `def setUp(self)`
- **method `ContextAndCacheKeyTests.tearDown`** [L120-121]: `def tearDown(self)`
- **test `ContextAndCacheKeyTests.test_source_bound_requests_for_each_available_language`** [L123-135]: `def test_source_bound_requests_for_each_available_language(self)`
- **test `ContextAndCacheKeyTests.test_cache_key_changes_on_source_boundary`** [L137-151]: `def test_cache_key_changes_on_source_boundary(self)`
- **test `ContextAndCacheKeyTests.test_cache_key_changes_on_policy_and_provider_and_model`** [L153-170]: `def test_cache_key_changes_on_policy_and_provider_and_model(self)`
- **class `BuildTranslationRequestTests(unittest.TestCase)`** [L173-298]
- **method `BuildTranslationRequestTests.setUp`** [L174-187]: `def setUp(self)`
- **method `BuildTranslationRequestTests.tearDown`** [L189-190]: `def tearDown(self)`
- **test `BuildTranslationRequestTests.test_unsupported_profile_rejected`** [L192-196]: `def test_unsupported_profile_rejected(self)`
- **test `BuildTranslationRequestTests.test_unknown_unit_rejected`** [L198-202]: `def test_unknown_unit_rejected(self)`
- **test `BuildTranslationRequestTests.test_continuity_findings_block_request`** [L204-210]: `def test_continuity_findings_block_request(self)`
- **test `BuildTranslationRequestTests.test_conflicting_glossary_resolution_blocks_request`** [L212-219]: `def test_conflicting_glossary_resolution_blocks_request(self)`
- **test `BuildTranslationRequestTests.test_malformed_structure_rejected`** [L221-225]: `def test_malformed_structure_rejected(self)`
- **test `BuildTranslationRequestTests.test_oversized_prompt_rejected`** [L227-235]: `def test_oversized_prompt_rejected(self)`
- **test `BuildTranslationRequestTests.test_dependency_unaffected_by_unrelated_structure_change`** [L237-247]: `def test_dependency_unaffected_by_unrelated_structure_change(self)`
- **test `BuildTranslationRequestTests.test_applicable_approved_glossary_reaches_provider_prompt`** [L249-262]: `def test_applicable_approved_glossary_reaches_provider_prompt(self)`
- **test `BuildTranslationRequestTests.test_unrelated_glossary_scope_does_not_change_cache_key`** [L264-285]: `def test_unrelated_glossary_scope_does_not_change_cache_key(self)`
- **test `BuildTranslationRequestTests.test_proposed_loaded_term_is_not_sent_as_an_instruction`** [L287-298]: `def test_proposed_loaded_term_is_not_sent_as_an_instruction(self)`
- **class `RunTranslationMockTests(unittest.TestCase)`** [L301-322]
- **method `RunTranslationMockTests.setUp`** [L302-308]: `def setUp(self)`
- **method `RunTranslationMockTests.tearDown`** [L310-311]: `def tearDown(self)`
- **test `RunTranslationMockTests.test_mock_result_is_non_hebrew_placeholder_never_approved`** [L313-322]: `def test_mock_result_is_non_hebrew_placeholder_never_approved(self)`
- **class `TranslationBudgetTests(unittest.TestCase)`** [L325-336]
- **test `TranslationBudgetTests.test_conservative_preflight_refuses_too_small_cap`** [L326-330]: `def test_conservative_preflight_refuses_too_small_cap(self)`
- **test `TranslationBudgetTests.test_preflight_emits_fifty_and_eighty_percent_notices`** [L332-336]: `def test_preflight_emits_fifty_and_eighty_percent_notices(self)`
- **class `FakeResponses`** [L339-347]
- **method `FakeResponses.__init__`** [L340-342]: `def __init__(self, response=None, exc=None)`
- **method `FakeResponses.create`** [L344-347]: `def create(self, **kwargs)`
- **class `FakeClient`** [L350-352]
- **method `FakeClient.__init__`** [L351-352]: `def __init__(self, response=None, exc=None)`
- **function `make_usage`** [L355-360]: `def make_usage(input_tokens=10, output_tokens=5)`
- **class `RunTranslationOpenAITests(unittest.TestCase)`** [L363-461]
- **method `RunTranslationOpenAITests.setUp`** [L364-373]: `def setUp(self)`
- **method `RunTranslationOpenAITests.tearDown`** [L375-376]: `def tearDown(self)`
- **test `RunTranslationOpenAITests.test_clean_hebrew_draft_is_draft_unapproved`** [L378-385]: `def test_clean_hebrew_draft_is_draft_unapproved(self)`
- **test `RunTranslationOpenAITests.test_tampered_prompt_is_rejected_before_adapter`** [L387-392]: `def test_tampered_prompt_is_rejected_before_adapter(self)`
- **test `RunTranslationOpenAITests.test_shared_budget_stops_after_call_limit`** [L394-402]: `def test_shared_budget_stops_after_call_limit(self)`
- **test `RunTranslationOpenAITests.test_missing_usage_stops_further_live_calls`** [L404-412]: `def test_missing_usage_stops_further_live_calls(self)`
- **test `RunTranslationOpenAITests.test_missing_hebrew_script_needs_human`** [L414-420]: `def test_missing_hebrew_script_needs_human(self)`
- **test `RunTranslationOpenAITests.test_transport_failure_is_explicit_and_never_approved`** [L422-428]: `def test_transport_failure_is_explicit_and_never_approved(self)`
- **test `RunTranslationOpenAITests.test_empty_response_is_explicit_failure`** [L430-435]: `def test_empty_response_is_explicit_failure(self)`
- **test `RunTranslationOpenAITests.test_missing_key_raises_before_network`** [L437-440]: `def test_missing_key_raises_before_network(self)`
- **test `RunTranslationOpenAITests.test_exact_request_params`** [L442-461]: `def test_exact_request_params(self)`
- **class `FormalChecksTests(unittest.TestCase)`** [L464-503]
- **test `FormalChecksTests.test_missing_number_flagged`** [L465-467]: `def test_missing_number_flagged(self)`
- **test `FormalChecksTests.test_number_present_not_flagged`** [L469-471]: `def test_number_present_not_flagged(self)`
- **test `FormalChecksTests.test_number_substring_and_duplicate_do_not_count_as_preserved`** [L473-475]: `def test_number_substring_and_duplicate_do_not_count_as_preserved(self)`
- **test `FormalChecksTests.test_missing_footnote_and_formula_tokens_are_reported`** [L477-481]: `def test_missing_footnote_and_formula_tokens_are_reported(self)`
- **test `FormalChecksTests.test_citation_missing_flagged`** [L483-485]: `def test_citation_missing_flagged(self)`
- **test `FormalChecksTests.test_proper_name_always_surfaced_not_asserted_wrong`** [L487-491]: `def test_proper_name_always_surfaced_not_asserted_wrong(self)`
- **test `FormalChecksTests.test_missing_hebrew_script_flagged`** [L493-495]: `def test_missing_hebrew_script_flagged(self)`
- **test `FormalChecksTests.test_clean_draft_no_findings_besides_names`** [L497-499]: `def test_clean_draft_no_findings_besides_names(self)`
- **test `FormalChecksTests.test_none_target_never_crashes`** [L501-503]: `def test_none_target_never_crashes(self)`
- **class `TranslationAdapterBuilderTests(unittest.TestCase)`** [L506-519]
- **test `TranslationAdapterBuilderTests.test_build_mock_adapter`** [L507-508]: `def test_build_mock_adapter(self)`
- **test `TranslationAdapterBuilderTests.test_build_supports_anthropic_provider`** [L510-515]: `def test_build_supports_anthropic_provider(self)`
- **test `TranslationAdapterBuilderTests.test_build_rejects_unsupported_model`** [L517-519]: `def test_build_rejects_unsupported_model(self)`
- **class `TranslationProfileTests(unittest.TestCase)`** [L522-671]
- **method `TranslationProfileTests.setUp`** [L523-531]: `def setUp(self)`
- **method `TranslationProfileTests.tearDown`** [L533-534]: `def tearDown(self)`
- **test `TranslationProfileTests.test_unsupported_literary_profile_still_rejects_unknown_id`** [L536-540]: `def test_unsupported_literary_profile_still_rejects_unknown_id(self)`
- **test `TranslationProfileTests.test_scholarly_and_literary_prompts_are_distinct_and_carry_markers`** [L542-559]: `def test_scholarly_and_literary_prompts_are_distinct_and_carry_markers(self)`
- **test `TranslationProfileTests.test_profiles_preserve_runtime_pack_context_and_uncertainty_rules`** [L561-574]: `def test_profiles_preserve_runtime_pack_context_and_uncertainty_rules(self)`
- **test `TranslationProfileTests.test_target_unit_only_instruction_distinguishes_source_context`** [L576-581]: `def test_target_unit_only_instruction_distinguishes_source_context(self)`
- **test `TranslationProfileTests.test_approved_decisions_appear_only_in_glossary_layer`** [L583-592]: `def test_approved_decisions_appear_only_in_glossary_layer(self)`
- **test `TranslationProfileTests.test_changing_layered_context_changes_cache_identity_but_is_stable`** [L594-617]: `def test_changing_layered_context_changes_cache_identity_but_is_stable(self)`
- **test `TranslationProfileTests.test_oversized_local_state_fails_closed`** [L619-624]: `def test_oversized_local_state_fails_closed(self)`
- **test `TranslationProfileTests.test_malformed_approved_decisions_fail_closed`** [L626-631]: `def test_malformed_approved_decisions_fail_closed(self)`
- **test `TranslationProfileTests.test_structured_completed_result_exposes_translation_text_and_null_note`** [L633-646]: `def test_structured_completed_result_exposes_translation_text_and_null_note(self)`
- **test `TranslationProfileTests.test_structured_result_with_brief_uncertainty_note`** [L648-663]: `def test_structured_result_with_brief_uncertainty_note(self)`
- **test `TranslationProfileTests.test_legacy_unstructured_mock_output_keeps_null_note`** [L665-671]: `def test_legacy_unstructured_mock_output_keeps_null_note(self)`

