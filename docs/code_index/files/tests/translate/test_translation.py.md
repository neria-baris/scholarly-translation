# `tests/translate/test_translation.py`

- Source: [tests/translate/test_translation.py](../../../../../tests/translate/test_translation.py)
- Kind: python
- Lines: 788

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import cmd_translate_unit, main` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 15, via unique basename)
- `from scholarly_translation.translate.glossary import new_store, propose_rule, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.adapter import MockTextGenerationAdapter, OpenAIConfigurationError, OpenAITextGenerationAdapter, RequestValidationError, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 19, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 26, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 27, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 28, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings, fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 29, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 30, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudget, TranslationBudgetError, TranslationRequestError, build_context, build_translation_request, compute_cache_key, run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 31, via unique basename)
- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 524, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 11, 12)

### Standard library

- `copy` (lines 1)
- `dataclasses` (lines 7)
- `hashlib` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 8)
- `tempfile` (lines 4)
- `types` (lines 9)
- `unittest` (lines 5, 6)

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

- **function `_human_decision`** [L42-46]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure_for_lines`** [L49-64]: `def _build_structure_for_lines(tmp_path, lines, language, unit_policy=None)`
- **function `_synthetic_source_structure`** [L67-94]: `def _synthetic_source_structure(tmp_path, language, text)` - A declared synthetic PDF envelope; source text is fixture data.
- **function `_approved_glossary`** [L97-106]: `def _approved_glossary(structure, unit, term, target_term, loaded=False, store=None)`
- **class `ContextAndCacheKeyTests(unittest.TestCase)`** [L109-183]
- **method `ContextAndCacheKeyTests.setUp`** [L110-121]: `def setUp(self)`
- **method `ContextAndCacheKeyTests.tearDown`** [L123-124]: `def tearDown(self)`
- **test `ContextAndCacheKeyTests.test_source_bound_requests_for_each_available_language`** [L126-138]: `def test_source_bound_requests_for_each_available_language(self)`
- **test `ContextAndCacheKeyTests.test_context_includes_only_same_reading_neighbors`** [L140-148]: `def test_context_includes_only_same_reading_neighbors(self)`
- **test `ContextAndCacheKeyTests.test_cache_key_changes_on_source_boundary`** [L150-164]: `def test_cache_key_changes_on_source_boundary(self)`
- **test `ContextAndCacheKeyTests.test_cache_key_changes_on_policy_and_provider_and_model`** [L166-183]: `def test_cache_key_changes_on_policy_and_provider_and_model(self)`
- **class `BuildTranslationRequestTests(unittest.TestCase)`** [L186-311]
- **method `BuildTranslationRequestTests.setUp`** [L187-200]: `def setUp(self)`
- **method `BuildTranslationRequestTests.tearDown`** [L202-203]: `def tearDown(self)`
- **test `BuildTranslationRequestTests.test_unsupported_profile_rejected`** [L205-209]: `def test_unsupported_profile_rejected(self)`
- **test `BuildTranslationRequestTests.test_unknown_unit_rejected`** [L211-215]: `def test_unknown_unit_rejected(self)`
- **test `BuildTranslationRequestTests.test_continuity_findings_block_request`** [L217-223]: `def test_continuity_findings_block_request(self)`
- **test `BuildTranslationRequestTests.test_conflicting_glossary_resolution_blocks_request`** [L225-232]: `def test_conflicting_glossary_resolution_blocks_request(self)`
- **test `BuildTranslationRequestTests.test_malformed_structure_rejected`** [L234-238]: `def test_malformed_structure_rejected(self)`
- **test `BuildTranslationRequestTests.test_oversized_prompt_rejected`** [L240-248]: `def test_oversized_prompt_rejected(self)`
- **test `BuildTranslationRequestTests.test_dependency_unaffected_by_unrelated_structure_change`** [L250-260]: `def test_dependency_unaffected_by_unrelated_structure_change(self)`
- **test `BuildTranslationRequestTests.test_applicable_approved_glossary_reaches_provider_prompt`** [L262-275]: `def test_applicable_approved_glossary_reaches_provider_prompt(self)`
- **test `BuildTranslationRequestTests.test_unrelated_glossary_scope_does_not_change_cache_key`** [L277-298]: `def test_unrelated_glossary_scope_does_not_change_cache_key(self)`
- **test `BuildTranslationRequestTests.test_proposed_loaded_term_is_not_sent_as_an_instruction`** [L300-311]: `def test_proposed_loaded_term_is_not_sent_as_an_instruction(self)`
- **class `RunTranslationMockTests(unittest.TestCase)`** [L314-335]
- **method `RunTranslationMockTests.setUp`** [L315-321]: `def setUp(self)`
- **method `RunTranslationMockTests.tearDown`** [L323-324]: `def tearDown(self)`
- **test `RunTranslationMockTests.test_mock_result_is_non_hebrew_placeholder_never_approved`** [L326-335]: `def test_mock_result_is_non_hebrew_placeholder_never_approved(self)`
- **class `TranslationBudgetTests(unittest.TestCase)`** [L338-349]
- **test `TranslationBudgetTests.test_conservative_preflight_refuses_too_small_cap`** [L339-343]: `def test_conservative_preflight_refuses_too_small_cap(self)`
- **test `TranslationBudgetTests.test_preflight_emits_fifty_and_eighty_percent_notices`** [L345-349]: `def test_preflight_emits_fifty_and_eighty_percent_notices(self)`
- **class `FakeResponses`** [L352-360]
- **method `FakeResponses.__init__`** [L353-355]: `def __init__(self, response=None, exc=None)`
- **method `FakeResponses.create`** [L357-360]: `def create(self, **kwargs)`
- **class `FakeClient`** [L363-365]
- **method `FakeClient.__init__`** [L364-365]: `def __init__(self, response=None, exc=None)`
- **function `make_usage`** [L368-373]: `def make_usage(input_tokens=10, output_tokens=5)`
- **class `RunTranslationOpenAITests(unittest.TestCase)`** [L376-474]
- **method `RunTranslationOpenAITests.setUp`** [L377-386]: `def setUp(self)`
- **method `RunTranslationOpenAITests.tearDown`** [L388-389]: `def tearDown(self)`
- **test `RunTranslationOpenAITests.test_clean_hebrew_draft_is_draft_unapproved`** [L391-398]: `def test_clean_hebrew_draft_is_draft_unapproved(self)`
- **test `RunTranslationOpenAITests.test_tampered_prompt_is_rejected_before_adapter`** [L400-405]: `def test_tampered_prompt_is_rejected_before_adapter(self)`
- **test `RunTranslationOpenAITests.test_shared_budget_stops_after_call_limit`** [L407-415]: `def test_shared_budget_stops_after_call_limit(self)`
- **test `RunTranslationOpenAITests.test_missing_usage_stops_further_live_calls`** [L417-425]: `def test_missing_usage_stops_further_live_calls(self)`
- **test `RunTranslationOpenAITests.test_missing_hebrew_script_needs_human`** [L427-433]: `def test_missing_hebrew_script_needs_human(self)`
- **test `RunTranslationOpenAITests.test_transport_failure_is_explicit_and_never_approved`** [L435-441]: `def test_transport_failure_is_explicit_and_never_approved(self)`
- **test `RunTranslationOpenAITests.test_empty_response_is_explicit_failure`** [L443-448]: `def test_empty_response_is_explicit_failure(self)`
- **test `RunTranslationOpenAITests.test_missing_key_raises_before_network`** [L450-453]: `def test_missing_key_raises_before_network(self)`
- **test `RunTranslationOpenAITests.test_exact_request_params`** [L455-474]: `def test_exact_request_params(self)`
- **class `FormalChecksTests(unittest.TestCase)`** [L477-516]
- **test `FormalChecksTests.test_missing_number_flagged`** [L478-480]: `def test_missing_number_flagged(self)`
- **test `FormalChecksTests.test_number_present_not_flagged`** [L482-484]: `def test_number_present_not_flagged(self)`
- **test `FormalChecksTests.test_number_substring_and_duplicate_do_not_count_as_preserved`** [L486-488]: `def test_number_substring_and_duplicate_do_not_count_as_preserved(self)`
- **test `FormalChecksTests.test_missing_footnote_and_formula_tokens_are_reported`** [L490-494]: `def test_missing_footnote_and_formula_tokens_are_reported(self)`
- **test `FormalChecksTests.test_citation_missing_flagged`** [L496-498]: `def test_citation_missing_flagged(self)`
- **test `FormalChecksTests.test_proper_name_always_surfaced_not_asserted_wrong`** [L500-504]: `def test_proper_name_always_surfaced_not_asserted_wrong(self)`
- **test `FormalChecksTests.test_missing_hebrew_script_flagged`** [L506-508]: `def test_missing_hebrew_script_flagged(self)`
- **test `FormalChecksTests.test_clean_draft_no_findings_besides_names`** [L510-512]: `def test_clean_draft_no_findings_besides_names(self)`
- **test `FormalChecksTests.test_none_target_never_crashes`** [L514-516]: `def test_none_target_never_crashes(self)`
- **class `TranslationAdapterBuilderTests(unittest.TestCase)`** [L519-532]
- **test `TranslationAdapterBuilderTests.test_build_mock_adapter`** [L520-521]: `def test_build_mock_adapter(self)`
- **test `TranslationAdapterBuilderTests.test_build_supports_anthropic_provider`** [L523-528]: `def test_build_supports_anthropic_provider(self)`
- **test `TranslationAdapterBuilderTests.test_build_rejects_unsupported_model`** [L530-532]: `def test_build_rejects_unsupported_model(self)`
- **class `TranslationProfileTests(unittest.TestCase)`** [L535-684]
- **method `TranslationProfileTests.setUp`** [L536-544]: `def setUp(self)`
- **method `TranslationProfileTests.tearDown`** [L546-547]: `def tearDown(self)`
- **test `TranslationProfileTests.test_unsupported_literary_profile_still_rejects_unknown_id`** [L549-553]: `def test_unsupported_literary_profile_still_rejects_unknown_id(self)`
- **test `TranslationProfileTests.test_scholarly_and_literary_prompts_are_distinct_and_carry_markers`** [L555-572]: `def test_scholarly_and_literary_prompts_are_distinct_and_carry_markers(self)`
- **test `TranslationProfileTests.test_profiles_preserve_runtime_pack_context_and_uncertainty_rules`** [L574-587]: `def test_profiles_preserve_runtime_pack_context_and_uncertainty_rules(self)`
- **test `TranslationProfileTests.test_target_unit_only_instruction_distinguishes_source_context`** [L589-594]: `def test_target_unit_only_instruction_distinguishes_source_context(self)`
- **test `TranslationProfileTests.test_approved_decisions_appear_only_in_glossary_layer`** [L596-605]: `def test_approved_decisions_appear_only_in_glossary_layer(self)`
- **test `TranslationProfileTests.test_changing_layered_context_changes_cache_identity_but_is_stable`** [L607-630]: `def test_changing_layered_context_changes_cache_identity_but_is_stable(self)`
- **test `TranslationProfileTests.test_oversized_local_state_fails_closed`** [L632-637]: `def test_oversized_local_state_fails_closed(self)`
- **test `TranslationProfileTests.test_malformed_approved_decisions_fail_closed`** [L639-644]: `def test_malformed_approved_decisions_fail_closed(self)`
- **test `TranslationProfileTests.test_structured_completed_result_exposes_translation_text_and_null_note`** [L646-659]: `def test_structured_completed_result_exposes_translation_text_and_null_note(self)`
- **test `TranslationProfileTests.test_structured_result_with_brief_uncertainty_note`** [L661-676]: `def test_structured_result_with_brief_uncertainty_note(self)`
- **test `TranslationProfileTests.test_legacy_unstructured_mock_output_keeps_null_note`** [L678-684]: `def test_legacy_unstructured_mock_output_keeps_null_note(self)`
- **class `TranslateUnitCLITests(unittest.TestCase)`** [L687-784]
- **method `TranslateUnitCLITests.setUp`** [L688-698]: `def setUp(self)`
- **method `TranslateUnitCLITests.tearDown`** [L700-701]: `def tearDown(self)`
- **test `TranslateUnitCLITests.test_mock_round_trip`** [L703-714]: `def test_mock_round_trip(self)`
- **test `TranslateUnitCLITests.test_public_cli_accepts_literary_profile`** [L716-729]: `def test_public_cli_accepts_literary_profile(self)`
- **test `TranslateUnitCLITests.test_refuses_to_overwrite_existing_draft`** [L731-741]: `def test_refuses_to_overwrite_existing_draft(self)`
- **test `TranslateUnitCLITests.test_refuses_output_colliding_with_structure`** [L743-749]: `def test_refuses_output_colliding_with_structure(self)`
- **test `TranslateUnitCLITests.test_unsafe_output_path_rejected`** [L751-757]: `def test_unsafe_output_path_rejected(self)`
- **test `TranslateUnitCLITests.test_openai_without_key_produces_no_call_or_output`** [L759-767]: `def test_openai_without_key_produces_no_call_or_output(self)`
- **test `TranslateUnitCLITests.test_unknown_unit_id_returns_nonzero_without_traceback`** [L769-775]: `def test_unknown_unit_id_returns_nonzero_without_traceback(self)`
- **test `TranslateUnitCLITests.test_malformed_structure_json_returns_nonzero`** [L777-784]: `def test_malformed_structure_json_returns_nonzero(self)`

