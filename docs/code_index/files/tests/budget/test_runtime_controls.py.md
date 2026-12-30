# `tests/budget/test_runtime_controls.py`

- Source: [tests/budget/test_runtime_controls.py](../../../../../tests/budget/test_runtime_controls.py)
- Kind: python
- Lines: 752

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import OpenAITextGenerationAdapter, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 12, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 16, via unique basename)
- `from scholarly_translation.budget.runtime_controls import BudgetExhaustedError, ControlStore, PersistentBudget, PolicyMismatchError, RuntimeCache, RuntimeControlsError, StoreCorruptionError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 17, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 27, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 28, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 29, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudgetError, build_translation_request, run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 30, via unique basename)
- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 278, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 353, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 369, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 390, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 409, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import MockTextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 414, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 443, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 469, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 489, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 490, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 624, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import OpenAIConfigurationError, OpenAITextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 637, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 649, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `concurrent` (lines 8)
- `hashlib` (lines 1)
- `json` (lines 2)
- `os` (lines 3)
- `pathlib` (lines 9)
- `sqlite3` (lines 4)
- `tempfile` (lines 5)
- `types` (lines 10)
- `unittest` (lines 6, 7)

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

- **function `_synthetic_structure`** [L37-64]: `def _synthetic_structure(tmp_path, language, text, name='source.bin')` - A minimal schema-3 structure; build_readings never opens the file bytes.
- **class `ControlStoreBasicsTests(unittest.TestCase)`** [L67-225]
- **method `ControlStoreBasicsTests.setUp`** [L68-70]: `def setUp(self)`
- **method `ControlStoreBasicsTests.tearDown`** [L72-73]: `def tearDown(self)`
- **test `ControlStoreBasicsTests.test_create_task_reserve_and_settle_cycle`** [L75-87]: `def test_create_task_reserve_and_settle_cycle(self)`
- **test `ControlStoreBasicsTests.test_mismatched_policy_rejected`** [L89-96]: `def test_mismatched_policy_rejected(self)`
- **test `ControlStoreBasicsTests.test_call_limit_enforced`** [L98-104]: `def test_call_limit_enforced(self)`
- **test `ControlStoreBasicsTests.test_hard_cap_enforced_before_call_limit`** [L106-113]: `def test_hard_cap_enforced_before_call_limit(self)`
- **test `ControlStoreBasicsTests.test_release_unstarted_frees_slot`** [L115-124]: `def test_release_unstarted_frees_slot(self)`
- **test `ControlStoreBasicsTests.test_failed_settlement_retains_reservation`** [L126-138]: `def test_failed_settlement_retains_reservation(self)`
- **test `ControlStoreBasicsTests.test_interrupted_in_flight_call_becomes_unknown_outcome`** [L140-158]: `def test_interrupted_in_flight_call_becomes_unknown_outcome(self)`
- **test `ControlStoreBasicsTests.test_anomalous_overage_freezes_task`** [L160-168]: `def test_anomalous_overage_freezes_task(self)`
- **test `ControlStoreBasicsTests.test_two_independently_opened_stores_share_cap`** [L170-178]: `def test_two_independently_opened_stores_share_cap(self)`
- **test `ControlStoreBasicsTests.test_invalid_policy_rejected`** [L180-185]: `def test_invalid_policy_rejected(self)`
- **test `ControlStoreBasicsTests.test_status_never_includes_prompt_or_text_fields`** [L187-194]: `def test_status_never_includes_prompt_or_text_fields(self)`
- **test `ControlStoreBasicsTests.test_missing_store_fails_closed_for_status`** [L196-198]: `def test_missing_store_fails_closed_for_status(self)`
- **test `ControlStoreBasicsTests.test_empty_file_fails_closed`** [L200-203]: `def test_empty_file_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_unknown_schema_version_fails_closed`** [L205-214]: `def test_unknown_schema_version_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_malformed_database_file_fails_closed`** [L216-219]: `def test_malformed_database_file_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_unknown_task_id_in_status_rejected`** [L221-225]: `def test_unknown_task_id_in_status_rejected(self)`
- **class `CacheTests(unittest.TestCase)`** [L228-273]
- **method `CacheTests.setUp`** [L229-232]: `def setUp(self)`
- **method `CacheTests.tearDown`** [L234-236]: `def tearDown(self)`
- **method `CacheTests.write_cache`** [L238-240]: `def write_cache(self, key, **entry)`
- **test `CacheTests.test_cache_roundtrip_only_stores_raw_result`** [L242-254]: `def test_cache_roundtrip_only_stores_raw_result(self)`
- **test `CacheTests.test_cache_rejects_non_completed_status`** [L256-259]: `def test_cache_rejects_non_completed_status(self)`
- **test `CacheTests.test_cache_miss_returns_none`** [L261-262]: `def test_cache_miss_returns_none(self)`
- **test `CacheTests.test_tampered_cache_entry_fails_closed`** [L264-273]: `def test_tampered_cache_entry_fails_closed(self)`
- **class `TokenCountFallbackTests(unittest.TestCase)`** [L276-287]
- **test `TokenCountFallbackTests.test_expected_count_without_tokenizer_data_is_realistic_and_the_bound_is_unchanged`** [L277-287]: `def test_expected_count_without_tokenizer_data_is_realistic_and_the_bound_is_unchanged(self)`
- **class `ValidateStorePathTests(unittest.TestCase)`** [L290-306]
- **test `ValidateStorePathTests.test_rejects_path_inside_source_tree`** [L291-294]: `def test_rejects_path_inside_source_tree(self)`
- **test `ValidateStorePathTests.test_rejects_alias_of_protected_input`** [L296-301]: `def test_rejects_alias_of_protected_input(self)`
- **test `ValidateStorePathTests.test_accepts_safe_separate_path`** [L303-306]: `def test_accepts_safe_separate_path(self)`
- **function `make_usage`** [L309-314]: `def make_usage(input_tokens=10, output_tokens=5)`
- **class `FakeResponses`** [L317-322]
- **method `FakeResponses.__init__`** [L318-319]: `def __init__(self, response)`
- **method `FakeResponses.create`** [L321-322]: `def create(self, **kwargs)`
- **class `FakeClient`** [L325-327]
- **method `FakeClient.__init__`** [L326-327]: `def __init__(self, response)`
- **class `CountingAdapter`** [L330-339] - Wraps a real adapter and counts dispatches, to prove a cache hit skips the call.
- **method `CountingAdapter.__init__`** [L333-335]: `def __init__(self, inner)`
- **method `CountingAdapter.generate`** [L337-339]: `def generate(self, prompt_text, model)`
- **class `TranslationIntegrationTests(unittest.TestCase)`** [L342-427]
- **method `TranslationIntegrationTests.setUp`** [L343-347]: `def setUp(self)`
- **method `TranslationIntegrationTests.tearDown`** [L349-350]: `def tearDown(self)`
- **test `TranslationIntegrationTests.test_controlled_cached_hebrew_draft_remains_unapproved`** [L352-366]: `def test_controlled_cached_hebrew_draft_remains_unapproved(self)`
- **test `TranslationIntegrationTests.test_persistent_budget_settles_and_updates_status`** [L368-387]: `def test_persistent_budget_settles_and_updates_status(self)`
- **test `TranslationIntegrationTests.test_persistent_budget_call_limit_raises_translation_budget_error`** [L389-406]: `def test_persistent_budget_call_limit_raises_translation_budget_error(self)`
- **test `TranslationIntegrationTests.test_cache_hit_skips_second_adapter_dispatch`** [L408-427]: `def test_cache_hit_skips_second_adapter_dispatch(self)`
- **class `PlanSettleTests(unittest.TestCase)`** [L430-507] - A call served by the ChatGPT plan settles at 0.0 as "chatgpt_plan" and stays cacheable.
- **method `PlanSettleTests.setUp`** [L433-437]: `def setUp(self)`
- **method `PlanSettleTests.tearDown`** [L439-440]: `def tearDown(self)`
- **method `PlanSettleTests._run`** [L442-455]: `def _run(self, observed_provider, counting)`
- **method `PlanSettleTests._adapter`** [L457-466]: `def _adapter(self, observed_provider)`
- **test `PlanSettleTests.test_plan_result_settles_free_and_is_cacheable`** [L468-478]: `def test_plan_result_settles_free_and_is_cacheable(self)`
- **test `PlanSettleTests.test_normal_result_still_priced`** [L480-486]: `def test_normal_result_still_priced(self)`
- **test `PlanSettleTests.test_unmetered_plan_result_is_not_cached_but_not_an_error`** [L488-507]: `def test_unmetered_plan_result_is_not_cached_but_not_an_error(self)`
- **class `DurableBoundaryRegressionTests(unittest.TestCase)`** [L510-748]
- **method `DurableBoundaryRegressionTests.setUp`** [L511-515]: `def setUp(self)`
- **method `DurableBoundaryRegressionTests._controls`** [L517-520]: `def _controls(self, store, provider='mock', max_calls=3)`
- **method `DurableBoundaryRegressionTests._execute`** [L522-525]: `def _execute(self, cache, budget, call=None, identity='identity-1', prompt='PRIVATE_PROMPT_SENTINEL', stage='translate', model='gpt-6-luna')`
- **test `DurableBoundaryRegressionTests.test_cache_hit_has_zero_current_usage_and_linked_append_only_event`** [L527-548]: `def test_cache_hit_has_zero_current_usage_and_linked_append_only_event(self)`
- **test `DurableBoundaryRegressionTests.test_namespaced_compatible_model_settles_and_replays_without_dispatch`** [L550-563]: `def test_namespaced_compatible_model_settles_and_replays_without_dispatch(self)`
- **test `DurableBoundaryRegressionTests.test_identity_prompt_stage_and_model_changes_each_dispatch`** [L565-571]: `def test_identity_prompt_stage_and_model_changes_each_dispatch(self)`
- **test `DurableBoundaryRegressionTests.test_inflight_duplicate_from_independent_store_never_dispatches`** [L573-583]: `def test_inflight_duplicate_from_independent_store_never_dispatches(self)`
- **test `DurableBoundaryRegressionTests.test_concurrent_independent_reservations_have_one_winner`** [L585-597]: `def test_concurrent_independent_reservations_have_one_winner(self)`
- **test `DurableBoundaryRegressionTests.test_unknown_live_usage_retains_hold_and_freezes_without_cache`** [L599-608]: `def test_unknown_live_usage_retains_hold_and_freezes_without_cache(self)`
- **test `DurableBoundaryRegressionTests.test_transport_exception_is_sanitized_and_hold_survives_reopen`** [L610-621]: `def test_transport_exception_is_sanitized_and_hold_survives_reopen(self)`
- **test `DurableBoundaryRegressionTests.test_local_configuration_failure_releases_without_freezing`** [L623-634]: `def test_local_configuration_failure_releases_without_freezing(self)`
- **test `DurableBoundaryRegressionTests.test_unsupported_reasoning_setting_releases_without_freezing`** [L636-646]: `def test_unsupported_reasoning_setting_releases_without_freezing(self)`
- **test `DurableBoundaryRegressionTests.test_plan_served_call_recovered_after_a_crash_is_free`** [L648-667]: `def test_plan_served_call_recovered_after_a_crash_is_free(self)`
- **test `DurableBoundaryRegressionTests.test_malformed_adapter_result_is_sanitized_and_frozen`** [L669-675]: `def test_malformed_adapter_result_is_sanitized_and_frozen(self)`
- **test `DurableBoundaryRegressionTests.test_reservation_overage_below_task_cap_still_freezes`** [L677-684]: `def test_reservation_overage_below_task_cap_still_freezes(self)`
- **test `DurableBoundaryRegressionTests.test_counter_reset_cannot_silently_restore_budget`** [L686-697]: `def test_counter_reset_cannot_silently_restore_budget(self)`
- **test `DurableBoundaryRegressionTests.test_cache_model_and_original_event_tampering_fail_closed`** [L699-709]: `def test_cache_model_and_original_event_tampering_fail_closed(self)`
- **test `DurableBoundaryRegressionTests.test_stages_share_one_durable_document_task`** [L711-717]: `def test_stages_share_one_durable_document_task(self)`
- **test `DurableBoundaryRegressionTests.test_invalid_task_or_policy_creates_no_task`** [L719-725]: `def test_invalid_task_or_policy_creates_no_task(self)`
- **test `DurableBoundaryRegressionTests.test_status_is_read_only_and_missing_store_not_created`** [L727-737]: `def test_status_is_read_only_and_missing_store_not_created(self)`
- **test `DurableBoundaryRegressionTests.test_protected_evidence_sidecar_hardlink_rejected`** [L739-748]: `def test_protected_evidence_sidecar_hardlink_rejected(self)`

