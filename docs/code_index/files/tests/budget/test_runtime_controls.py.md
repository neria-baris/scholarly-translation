# `tests/budget/test_runtime_controls.py`

- Source: [tests/budget/test_runtime_controls.py](../../../../../tests/budget/test_runtime_controls.py)
- Kind: python
- Lines: 818

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import OpenAITextGenerationAdapter, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 18, via unique basename)
- `from scholarly_translation.budget.runtime_controls import BudgetExhaustedError, ControlStore, PersistentBudget, PolicyMismatchError, RuntimeCache, RuntimeControlsError, StoreCorruptionError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 29, via unique basename)
- `from scholarly_translation.review.semantic_review import build_semantic_review_request, run_semantic_review` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 30, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 34, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 35, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudgetError, build_translation_request, run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 36, via unique basename)
- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 284, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 359, via unique basename) (inside a function)
- `from scholarly_translation.review.human_review import resolve_review_unit` -> [scholarly_translation/review/human_review.py](../../scholarly_translation/review/human_review.py.md) (line 360, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 377, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 398, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 417, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import MockTextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 422, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 451, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 477, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 497, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 498, via unique basename) (inside a function)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 532, via unique basename) (inside a function)
- `from scholarly_translation.translate.translation import run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 533, via unique basename) (inside a function)
- `from scholarly_translation.review.semantic_review import FakeSemanticCritic` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 552, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 681, via unique basename) (inside a function)
- `from scholarly_translation.models.adapter import OpenAIConfigurationError, OpenAITextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 694, via unique basename) (inside a function)
- `from scholarly_translation.models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 706, via unique basename) (inside a function)
- `from scholarly_translation.__main__ import _open_runtime_controls` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 769, via unique basename) (inside a function)
- `from scholarly_translation.__main__ import _open_runtime_controls` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 786, via unique basename) (inside a function)
- `from scholarly_translation.__main__ import main` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 794, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `concurrent` (lines 9)
- `contextlib` (lines 10)
- `hashlib` (lines 1)
- `io` (lines 2)
- `json` (lines 3)
- `os` (lines 4)
- `pathlib` (lines 11)
- `sqlite3` (lines 5)
- `tempfile` (lines 6)
- `types` (lines 12)
- `unittest` (lines 7, 8)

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

- **function `_synthetic_structure`** [L43-70]: `def _synthetic_structure(tmp_path, language, text, name='source.bin')` - A minimal schema-3 structure; build_readings never opens the file bytes.
- **class `ControlStoreBasicsTests(unittest.TestCase)`** [L73-231]
- **method `ControlStoreBasicsTests.setUp`** [L74-76]: `def setUp(self)`
- **method `ControlStoreBasicsTests.tearDown`** [L78-79]: `def tearDown(self)`
- **test `ControlStoreBasicsTests.test_create_task_reserve_and_settle_cycle`** [L81-93]: `def test_create_task_reserve_and_settle_cycle(self)`
- **test `ControlStoreBasicsTests.test_mismatched_policy_rejected`** [L95-102]: `def test_mismatched_policy_rejected(self)`
- **test `ControlStoreBasicsTests.test_call_limit_enforced`** [L104-110]: `def test_call_limit_enforced(self)`
- **test `ControlStoreBasicsTests.test_hard_cap_enforced_before_call_limit`** [L112-119]: `def test_hard_cap_enforced_before_call_limit(self)`
- **test `ControlStoreBasicsTests.test_release_unstarted_frees_slot`** [L121-130]: `def test_release_unstarted_frees_slot(self)`
- **test `ControlStoreBasicsTests.test_failed_settlement_retains_reservation`** [L132-144]: `def test_failed_settlement_retains_reservation(self)`
- **test `ControlStoreBasicsTests.test_interrupted_in_flight_call_becomes_unknown_outcome`** [L146-164]: `def test_interrupted_in_flight_call_becomes_unknown_outcome(self)`
- **test `ControlStoreBasicsTests.test_anomalous_overage_freezes_task`** [L166-174]: `def test_anomalous_overage_freezes_task(self)`
- **test `ControlStoreBasicsTests.test_two_independently_opened_stores_share_cap`** [L176-184]: `def test_two_independently_opened_stores_share_cap(self)`
- **test `ControlStoreBasicsTests.test_invalid_policy_rejected`** [L186-191]: `def test_invalid_policy_rejected(self)`
- **test `ControlStoreBasicsTests.test_status_never_includes_prompt_or_text_fields`** [L193-200]: `def test_status_never_includes_prompt_or_text_fields(self)`
- **test `ControlStoreBasicsTests.test_missing_store_fails_closed_for_status`** [L202-204]: `def test_missing_store_fails_closed_for_status(self)`
- **test `ControlStoreBasicsTests.test_empty_file_fails_closed`** [L206-209]: `def test_empty_file_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_unknown_schema_version_fails_closed`** [L211-220]: `def test_unknown_schema_version_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_malformed_database_file_fails_closed`** [L222-225]: `def test_malformed_database_file_fails_closed(self)`
- **test `ControlStoreBasicsTests.test_unknown_task_id_in_status_rejected`** [L227-231]: `def test_unknown_task_id_in_status_rejected(self)`
- **class `CacheTests(unittest.TestCase)`** [L234-279]
- **method `CacheTests.setUp`** [L235-238]: `def setUp(self)`
- **method `CacheTests.tearDown`** [L240-242]: `def tearDown(self)`
- **method `CacheTests.write_cache`** [L244-246]: `def write_cache(self, key, **entry)`
- **test `CacheTests.test_cache_roundtrip_only_stores_raw_result`** [L248-260]: `def test_cache_roundtrip_only_stores_raw_result(self)`
- **test `CacheTests.test_cache_rejects_non_completed_status`** [L262-265]: `def test_cache_rejects_non_completed_status(self)`
- **test `CacheTests.test_cache_miss_returns_none`** [L267-268]: `def test_cache_miss_returns_none(self)`
- **test `CacheTests.test_tampered_cache_entry_fails_closed`** [L270-279]: `def test_tampered_cache_entry_fails_closed(self)`
- **class `TokenCountFallbackTests(unittest.TestCase)`** [L282-293]
- **test `TokenCountFallbackTests.test_expected_count_without_tokenizer_data_is_realistic_and_the_bound_is_unchanged`** [L283-293]: `def test_expected_count_without_tokenizer_data_is_realistic_and_the_bound_is_unchanged(self)`
- **class `ValidateStorePathTests(unittest.TestCase)`** [L296-312]
- **test `ValidateStorePathTests.test_rejects_path_inside_source_tree`** [L297-300]: `def test_rejects_path_inside_source_tree(self)`
- **test `ValidateStorePathTests.test_rejects_alias_of_protected_input`** [L302-307]: `def test_rejects_alias_of_protected_input(self)`
- **test `ValidateStorePathTests.test_accepts_safe_separate_path`** [L309-312]: `def test_accepts_safe_separate_path(self)`
- **function `make_usage`** [L315-320]: `def make_usage(input_tokens=10, output_tokens=5)`
- **class `FakeResponses`** [L323-328]
- **method `FakeResponses.__init__`** [L324-325]: `def __init__(self, response)`
- **method `FakeResponses.create`** [L327-328]: `def create(self, **kwargs)`
- **class `FakeClient`** [L331-333]
- **method `FakeClient.__init__`** [L332-333]: `def __init__(self, response)`
- **class `CountingAdapter`** [L336-345] - Wraps a real adapter and counts dispatches, to prove a cache hit skips the call.
- **method `CountingAdapter.__init__`** [L339-341]: `def __init__(self, inner)`
- **method `CountingAdapter.generate`** [L343-345]: `def generate(self, prompt_text, model)`
- **class `TranslationIntegrationTests(unittest.TestCase)`** [L348-435]
- **method `TranslationIntegrationTests.setUp`** [L349-353]: `def setUp(self)`
- **method `TranslationIntegrationTests.tearDown`** [L355-356]: `def tearDown(self)`
- **test `TranslationIntegrationTests.test_controlled_cached_hebrew_draft_remains_reviewable_and_unapproved`** [L358-374]: `def test_controlled_cached_hebrew_draft_remains_reviewable_and_unapproved(self)`
- **test `TranslationIntegrationTests.test_persistent_budget_settles_and_updates_status`** [L376-395]: `def test_persistent_budget_settles_and_updates_status(self)`
- **test `TranslationIntegrationTests.test_persistent_budget_call_limit_raises_translation_budget_error`** [L397-414]: `def test_persistent_budget_call_limit_raises_translation_budget_error(self)`
- **test `TranslationIntegrationTests.test_cache_hit_skips_second_adapter_dispatch`** [L416-435]: `def test_cache_hit_skips_second_adapter_dispatch(self)`
- **class `PlanSettleTests(unittest.TestCase)`** [L438-515] - A call served by the ChatGPT plan settles at 0.0 as "chatgpt_plan" and stays cacheable.
- **method `PlanSettleTests.setUp`** [L441-445]: `def setUp(self)`
- **method `PlanSettleTests.tearDown`** [L447-448]: `def tearDown(self)`
- **method `PlanSettleTests._run`** [L450-463]: `def _run(self, observed_provider, counting)`
- **method `PlanSettleTests._adapter`** [L465-474]: `def _adapter(self, observed_provider)`
- **test `PlanSettleTests.test_plan_result_settles_free_and_is_cacheable`** [L476-486]: `def test_plan_result_settles_free_and_is_cacheable(self)`
- **test `PlanSettleTests.test_normal_result_still_priced`** [L488-494]: `def test_normal_result_still_priced(self)`
- **test `PlanSettleTests.test_unmetered_plan_result_is_not_cached_but_not_an_error`** [L496-515]: `def test_unmetered_plan_result_is_not_cached_but_not_an_error(self)`
- **class `SemanticReviewIntegrationTests(unittest.TestCase)`** [L518-564]
- **method `SemanticReviewIntegrationTests.setUp`** [L519-526]: `def setUp(self)`
- **method `SemanticReviewIntegrationTests.tearDown`** [L528-529]: `def tearDown(self)`
- **method `SemanticReviewIntegrationTests._draft`** [L531-543]: `def _draft(self)`
- **test `SemanticReviewIntegrationTests.test_critic_cache_hit_skips_second_dispatch`** [L545-564]: `def test_critic_cache_hit_skips_second_dispatch(self)`
- **class `DurableBoundaryRegressionTests(unittest.TestCase)`** [L567-814]
- **method `DurableBoundaryRegressionTests.setUp`** [L568-572]: `def setUp(self)`
- **method `DurableBoundaryRegressionTests._controls`** [L574-577]: `def _controls(self, store, provider='mock', max_calls=3)`
- **method `DurableBoundaryRegressionTests._execute`** [L579-582]: `def _execute(self, cache, budget, call=None, identity='identity-1', prompt='PRIVATE_PROMPT_SENTINEL', stage='translate', model='gpt-6-luna')`
- **test `DurableBoundaryRegressionTests.test_cache_hit_has_zero_current_usage_and_linked_append_only_event`** [L584-605]: `def test_cache_hit_has_zero_current_usage_and_linked_append_only_event(self)`
- **test `DurableBoundaryRegressionTests.test_namespaced_compatible_model_settles_and_replays_without_dispatch`** [L607-620]: `def test_namespaced_compatible_model_settles_and_replays_without_dispatch(self)`
- **test `DurableBoundaryRegressionTests.test_identity_prompt_stage_and_model_changes_each_dispatch`** [L622-628]: `def test_identity_prompt_stage_and_model_changes_each_dispatch(self)`
- **test `DurableBoundaryRegressionTests.test_inflight_duplicate_from_independent_store_never_dispatches`** [L630-640]: `def test_inflight_duplicate_from_independent_store_never_dispatches(self)`
- **test `DurableBoundaryRegressionTests.test_concurrent_independent_reservations_have_one_winner`** [L642-654]: `def test_concurrent_independent_reservations_have_one_winner(self)`
- **test `DurableBoundaryRegressionTests.test_unknown_live_usage_retains_hold_and_freezes_without_cache`** [L656-665]: `def test_unknown_live_usage_retains_hold_and_freezes_without_cache(self)`
- **test `DurableBoundaryRegressionTests.test_transport_exception_is_sanitized_and_hold_survives_reopen`** [L667-678]: `def test_transport_exception_is_sanitized_and_hold_survives_reopen(self)`
- **test `DurableBoundaryRegressionTests.test_local_configuration_failure_releases_without_freezing`** [L680-691]: `def test_local_configuration_failure_releases_without_freezing(self)`
- **test `DurableBoundaryRegressionTests.test_unsupported_reasoning_setting_releases_without_freezing`** [L693-703]: `def test_unsupported_reasoning_setting_releases_without_freezing(self)`
- **test `DurableBoundaryRegressionTests.test_plan_served_call_recovered_after_a_crash_is_free`** [L705-724]: `def test_plan_served_call_recovered_after_a_crash_is_free(self)`
- **test `DurableBoundaryRegressionTests.test_malformed_adapter_result_is_sanitized_and_frozen`** [L726-732]: `def test_malformed_adapter_result_is_sanitized_and_frozen(self)`
- **test `DurableBoundaryRegressionTests.test_reservation_overage_below_task_cap_still_freezes`** [L734-741]: `def test_reservation_overage_below_task_cap_still_freezes(self)`
- **test `DurableBoundaryRegressionTests.test_counter_reset_cannot_silently_restore_budget`** [L743-754]: `def test_counter_reset_cannot_silently_restore_budget(self)`
- **test `DurableBoundaryRegressionTests.test_cache_model_and_original_event_tampering_fail_closed`** [L756-766]: `def test_cache_model_and_original_event_tampering_fail_closed(self)`
- **test `DurableBoundaryRegressionTests.test_cli_omitted_path_opens_durable_default_and_shared_document_task`** [L768-783]: `def test_cli_omitted_path_opens_durable_default_and_shared_document_task(self)`
- **test `DurableBoundaryRegressionTests.test_invalid_cli_policy_does_not_create_store`** [L785-791]: `def test_invalid_cli_policy_does_not_create_store(self)`
- **test `DurableBoundaryRegressionTests.test_public_status_is_read_only_and_missing_store_not_created`** [L793-803]: `def test_public_status_is_read_only_and_missing_store_not_created(self)`
- **test `DurableBoundaryRegressionTests.test_protected_evidence_sidecar_hardlink_rejected`** [L805-814]: `def test_protected_evidence_sidecar_hardlink_rejected(self)`

