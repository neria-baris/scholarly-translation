# `scholarly_translation/budget/runtime_controls.py`

- Source: [scholarly_translation/budget/runtime_controls.py](../../../../../scholarly_translation/budget/runtime_controls.py)
- Kind: python
- Lines: 756

## Module docstring

> Persistent local call reservations, verified raw-result cache and usage events.

## Imports

### Internal (repo files)

- `from ..core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 19, via relative)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 103, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 487, via relative) (inside a function)
- `from ..models.adapter import PRICING_VERSION, OPENAI_MAX_OUTPUT_TOKENS` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 539, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 566, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 567, via relative) (inside a function)
- `from .token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](token_counting.py.md) (line 568, via relative) (inside a function)
- `from ..models.catalog import estimate_cost` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 569, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 598, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 605, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 627, via relative) (inside a function)
- `from ..models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 640, via relative) (inside a function)
- `from ..models.adapter import TextGenerationResult, OpenAIConfigurationError, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 653, via relative) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 654, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 655, via relative) (inside a function)
- `from ..models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../models/chatgpt_plan.py.md) (line 735, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
- `contextlib` (lines 14)
- `datetime` (lines 15)
- `decimal` (lines 16)
- `json` (lines 9)
- `math` (lines 10)
- `pathlib` (lines 17)
- `re` (lines 11)
- `sqlite3` (lines 12)
- `time` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 595, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 600, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 623, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 755, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1149, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 40, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 385, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 527, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 28, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 66, import)
- [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 17, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 15, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 16, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 19, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 422, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 23, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 16, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 17, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 15, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 406, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 14, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 24, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 17, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 17, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 21, import)
- [tests/ui/test_automation_1.py](../../tests/ui/test_automation_1.py.md) (line 24, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 10, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 12, import)

## Top-level constants

- `COMPLETED_STATUSES`
- `DEFAULT_CONTROL_STORE`
- `DEFAULT_HARD_LIST_USD`
- `DEFAULT_MAX_CALLS`
- `DEFAULT_TASK_ID`
- `SCALE`
- `SCHEMA_VERSION`

## Classes and functions

- **class `RuntimeControlsError(ValueError)`** [L30-31] - Sanitized, fail-closed control error.
- **class `PolicyMismatchError(RuntimeControlsError)`** [L34-35]
- **class `BudgetExhaustedError(RuntimeControlsError)`** [L38-39]
- **class `StoreCorruptionError(RuntimeControlsError)`** [L42-43]
- **class `_CacheReady(RuntimeControlsError)`** [L46-47]
- **function `_now`** [L50-51]: `def _now()`
- **function `_money`** [L54-57]: `def _money(value, floor=False)`
- **function `_identifier`** [L60-61]: `def _identifier(value)`
- **function `_model_identifier`** [L64-68]: `def _model_identifier(value)` - Provider model names can contain namespaces and exceed task-ID length.
- **function `_usage`** [L71-74]: `def _usage(value)`
- **function `_policy_fingerprint`** [L77-78]: `def _policy_fingerprint(max_calls, hard_list_usd, pricing_version, output_cap)`
- **function `validate_store_path`** [L81-99]: `def validate_store_path(path, protected_paths=())`
- **function `_raw_result`** [L102-115]: `def _raw_result(result, provider, status, model=None, custom_rates=None)`
- **class `ControlStore`** [L118-532]
- **method `ControlStore.__init__`** [L119-147]: `def __init__(self, path, create=True)`
- **method `ControlStore.close`** [L149-152]: `def close(self)`
- **method `ControlStore.__enter__`** [L154-155]: `def __enter__(self)`
- **method `ControlStore.__exit__`** [L157-158]: `def __exit__(self, *exc)`
- **method `ControlStore._transaction`** [L161-171]: `def _transaction(self)` decorators: @contextmanager
- **method `ControlStore._init_schema`** [L173-189]: `def _init_schema(self)`
- **method `ControlStore._check_schema`** [L191-205]: `def _check_schema(self)`
- **method `ControlStore._valid_policy`** [L208-211]: `def _valid_policy(max_calls, hard_list_usd, pricing_version, output_cap)` decorators: @staticmethod
- **method `ControlStore._task`** [L213-249]: `def _task(self, task_id)`
- **method `ControlStore.get_or_create_task`** [L251-262]: `def get_or_create_task(self, task_id, max_calls, hard_list_usd, pricing_version, output_cap)`
- **method `ControlStore._event`** [L264-269]: `def _event(self, task_id, stage, outcome, metadata, reservation=0, estimate=None, parent=None, actual='unknown')`
- **method `ControlStore.reserve`** [L271-297]: `def reserve(self, task_id, *, stage, worst_case_usd, document_id=None, unit_id=None, reason=None, provider=None, model=None, prompt_hash=None, policy_hash=None, cache_key=None, metadata=None, protect_tail_usd=0.0)`
- **method `ControlStore.release_unstarted`** [L299-307]: `def release_unstarted(self, event_id)`
- **method `ControlStore.settle`** [L309-342]: `def settle(self, event_id, *, token_usage, estimate, observed_model=None, actual_charge='unknown', latency=None, outcome='completed', cache_entry=None)`
- **method `ControlStore.mark_interrupted`** [L344-354]: `def mark_interrupted(self, task_id)` - No worker runs this task (caller guarantees it): every call still
- **method `ControlStore.uncertain_calls`** [L358-372]: `def uncertain_calls(self, task_id)` - Uncertain reservations with their settlement facts: ``known_usd`` is the
- **method `ControlStore.user_settle`** [L374-393]: `def user_settle(self, task_id, event_id)` - User accepts an uncertain call's charge: the observed list estimate when
- **method `ControlStore.user_resume`** [L395-402]: `def user_resume(self, task_id)` - User releases the stop flag; refused while any call is still uncertain.
- **method `ControlStore.user_evict_cache`** [L404-423]: `def user_evict_cache(self, task_id, *, stage, prompt_hash)` - User asked to send a step again after its saved response failed validation:
- **method `ControlStore.user_raise_limits`** [L425-441]: `def user_raise_limits(self, task_id, *, max_calls=None, hard_list_usd=None)` - User raises the task's call count and/or list-price ceiling (never lowers).
- **method `ControlStore.cache_lookup`** [L443-456]: `def cache_lookup(self, cache_key, expected=None)`
- **method `ControlStore._cache_write`** [L458-463]: `def _cache_write(self, cache_key, *, stage, provider, model, status, result, event_id=None)`
- **method `ControlStore.cache_store`** [L465-467]: `def cache_store(self, cache_key, **kwargs)`
- **method `ControlStore.record_cache_hit`** [L469-474]: `def record_cache_hit(self, task_id, *, stage, cache_hash, source_event_id, document_id=None, unit_id=None, metadata=None)`
- **method `ControlStore.remaining_list_usd`** [L476-482]: `def remaining_list_usd(self, task_id)` - Hard list-price ceiling minus everything already spent or held in
- **method `ControlStore.reconcile_received`** [L484-505]: `def reconcile_received(self, event_id, result, *, task_id, stage, provider, model, prompt_text, pricing_provider, custom_rates=None)` - Settle exactly the journal's original reservation, never send again.
- **method `ControlStore.status`** [L507-532]: `def status(self, task_id)`
- **class `PersistentBudget`** [L535-631]
- **method `PersistentBudget.__init__`** [L536-563]: `def __init__(self, store, task_id, *, max_calls, hard_list_usd, stage, provider, model, document_id=None, unit_id=None, pricing_version=None, output_cap=None, max_prompt_bytes=None, call_output_cap=None, custom_rates=None, pricing_provider=None)`
- **method `PersistentBudget.amount`** [L565-587]: `def amount(self, prompt_text)`
- **method `PersistentBudget.remaining_list_usd`** [L589-590]: `def remaining_list_usd(self)`
- **method `PersistentBudget.require_tail`** [L592-602]: `def require_tail(self, tail_usd)` - Fail closed, before reserving a call, unless enough of the hard
- **method `PersistentBudget.reserve`** [L604-620]: `def reserve(self, prompt_text, protect_tail_usd=0.0)`
- **method `PersistentBudget.release_unstarted`** [L622-624]: `def release_unstarted(self)`
- **method `PersistentBudget.record`** [L626-631]: `def record(self, token_usage)`
- **class `RuntimeCache`** [L634-756]
- **method `RuntimeCache.__init__`** [L635-637]: `def __init__(self, store, *, stage, provider, model)`
- **method `RuntimeCache.lookup`** [L639-645]: `def lookup(self, cache_key)`
- **method `RuntimeCache.put`** [L647-649]: `def put(self, cache_key, result)`
- **method `RuntimeCache.execute`** [L651-756]: `def execute(self, identity, prompt_text, model, call, *, stage, metadata, budget=None, protect_tail_usd=0.0, on_dispatched=None, on_received=None)`

