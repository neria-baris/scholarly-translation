# `scholarly_translation/budget/runtime_controls.py`

- Source: [scholarly_translation/budget/runtime_controls.py](../../../../../scholarly_translation/budget/runtime_controls.py)
- Kind: python
- Lines: 790

## Module docstring

> Persistent local call reservations, verified raw-result cache and usage events.

## Imports

### Internal (repo files)

- `from ..core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 20, via relative)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 104, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 517, via relative) (inside a function)
- `from ..models.adapter import PRICING_VERSION, OPENAI_MAX_OUTPUT_TOKENS` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 573, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 600, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 601, via relative) (inside a function)
- `from .token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](token_counting.py.md) (line 602, via relative) (inside a function)
- `from ..models.catalog import estimate_cost` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 603, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 632, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 639, via relative) (inside a function)
- `from ..models.adapter import estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 661, via relative) (inside a function)
- `from ..models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 674, via relative) (inside a function)
- `from ..models.adapter import TextGenerationResult, OpenAIConfigurationError, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 687, via relative) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 688, via relative) (inside a function)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 689, via relative) (inside a function)
- `from ..models.chatgpt_plan import PLAN_PROVIDER_ID` -> [scholarly_translation/models/chatgpt_plan.py](../models/chatgpt_plan.py.md) (line 769, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
- `contextlib` (lines 15)
- `datetime` (lines 16)
- `decimal` (lines 17)
- `json` (lines 9)
- `math` (lines 10)
- `pathlib` (lines 18)
- `re` (lines 11)
- `sqlite3` (lines 12)
- `threading` (lines 13)
- `time` (lines 14)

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
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 42, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 392, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 540, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 31, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 58, import)
- [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 17, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 15, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 16, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 19, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 297, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 548, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 23, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 16, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 17, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 15, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 14, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 24, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 17, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 18, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 11, import)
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
- `_WRITE_LOCKS`

## Classes and functions

- **class `RuntimeControlsError(ValueError)`** [L31-32] - Sanitized, fail-closed control error.
- **class `PolicyMismatchError(RuntimeControlsError)`** [L35-36]
- **class `BudgetExhaustedError(RuntimeControlsError)`** [L39-40]
- **class `StoreCorruptionError(RuntimeControlsError)`** [L43-44]
- **class `_CacheReady(RuntimeControlsError)`** [L47-48]
- **function `_now`** [L51-52]: `def _now()`
- **function `_money`** [L55-58]: `def _money(value, floor=False)`
- **function `_identifier`** [L61-62]: `def _identifier(value)`
- **function `_model_identifier`** [L65-69]: `def _model_identifier(value)` - Provider model names can contain namespaces and exceed task-ID length.
- **function `_usage`** [L72-75]: `def _usage(value)`
- **function `_policy_fingerprint`** [L78-79]: `def _policy_fingerprint(max_calls, hard_list_usd, pricing_version, output_cap)`
- **function `validate_store_path`** [L82-100]: `def validate_store_path(path, protected_paths=())`
- **function `_raw_result`** [L103-116]: `def _raw_result(result, provider, status, model=None, custom_rates=None)`
- **class `ControlStore`** [L124-566]
- **method `ControlStore.__init__`** [L125-153]: `def __init__(self, path, create=True)`
- **method `ControlStore.close`** [L155-158]: `def close(self)`
- **method `ControlStore.__enter__`** [L160-161]: `def __enter__(self)`
- **method `ControlStore.__exit__`** [L163-164]: `def __exit__(self, *exc)`
- **method `ControlStore._transaction`** [L167-178]: `def _transaction(self)` decorators: @contextmanager
- **method `ControlStore._init_schema`** [L180-196]: `def _init_schema(self)`
- **method `ControlStore._check_schema`** [L198-212]: `def _check_schema(self)`
- **method `ControlStore._valid_policy`** [L215-218]: `def _valid_policy(max_calls, hard_list_usd, pricing_version, output_cap)` decorators: @staticmethod
- **method `ControlStore._snapshot`** [L221-230]: `def _snapshot(self)` decorators: @contextmanager - Several reads of one moment: calls that run together write through other connections.
- **method `ControlStore._task`** [L232-234]: `def _task(self, task_id)`
- **method `ControlStore._read_task`** [L236-272]: `def _read_task(self, task_id)`
- **method `ControlStore.get_or_create_task`** [L274-285]: `def get_or_create_task(self, task_id, max_calls, hard_list_usd, pricing_version, output_cap)`
- **method `ControlStore._event`** [L287-292]: `def _event(self, task_id, stage, outcome, metadata, reservation=0, estimate=None, parent=None, actual='unknown')`
- **method `ControlStore.reserve`** [L294-320]: `def reserve(self, task_id, *, stage, worst_case_usd, document_id=None, unit_id=None, reason=None, provider=None, model=None, prompt_hash=None, policy_hash=None, cache_key=None, metadata=None, protect_tail_usd=0.0)`
- **method `ControlStore.release_unstarted`** [L322-330]: `def release_unstarted(self, event_id)`
- **method `ControlStore.settle`** [L332-365]: `def settle(self, event_id, *, token_usage, estimate, observed_model=None, actual_charge='unknown', latency=None, outcome='completed', cache_entry=None)`
- **method `ControlStore.mark_interrupted`** [L367-379]: `def mark_interrupted(self, task_id, received=())` - No worker runs this task (caller guarantees it): every call still
- **method `ControlStore.uncertain_calls`** [L383-397]: `def uncertain_calls(self, task_id)` - Uncertain reservations with their settlement facts: ``known_usd`` is the
- **method `ControlStore.user_settle`** [L399-418]: `def user_settle(self, task_id, event_id)` - User accepts an uncertain call's charge: the observed list estimate when
- **method `ControlStore.user_resume`** [L420-427]: `def user_resume(self, task_id)` - User releases the stop flag; refused while any call is still uncertain.
- **method `ControlStore.user_evict_cache`** [L429-448]: `def user_evict_cache(self, task_id, *, stage, prompt_hash)` - User asked to send a step again after its saved response failed validation:
- **method `ControlStore.user_raise_limits`** [L450-466]: `def user_raise_limits(self, task_id, *, max_calls=None, hard_list_usd=None)` - User raises the task's call count and/or list-price ceiling (never lowers).
- **method `ControlStore.cache_lookup`** [L468-481]: `def cache_lookup(self, cache_key, expected=None)`
- **method `ControlStore._cache_write`** [L483-488]: `def _cache_write(self, cache_key, *, stage, provider, model, status, result, event_id=None)`
- **method `ControlStore.cache_store`** [L490-492]: `def cache_store(self, cache_key, **kwargs)`
- **method `ControlStore.record_cache_hit`** [L494-499]: `def record_cache_hit(self, task_id, *, stage, cache_hash, source_event_id, document_id=None, unit_id=None, metadata=None)`
- **method `ControlStore.remaining_list_usd`** [L501-507]: `def remaining_list_usd(self, task_id)` - Hard list-price ceiling minus everything already spent or held in
- **method `ControlStore.settled_cleanly`** [L509-512]: `def settled_cleanly(self, event_id)` - True when this call ended with known usage inside its reservation.
- **method `ControlStore.reconcile_received`** [L514-535]: `def reconcile_received(self, event_id, result, *, task_id, stage, provider, model, prompt_text, pricing_provider, custom_rates=None)` - Settle exactly the journal's original reservation, never send again.
- **method `ControlStore.status`** [L537-539]: `def status(self, task_id)`
- **method `ControlStore._read_status`** [L541-566]: `def _read_status(self, task_id)`
- **class `PersistentBudget`** [L569-665]
- **method `PersistentBudget.__init__`** [L570-597]: `def __init__(self, store, task_id, *, max_calls, hard_list_usd, stage, provider, model, document_id=None, unit_id=None, pricing_version=None, output_cap=None, max_prompt_bytes=None, call_output_cap=None, custom_rates=None, pricing_provider=None)`
- **method `PersistentBudget.amount`** [L599-621]: `def amount(self, prompt_text)`
- **method `PersistentBudget.remaining_list_usd`** [L623-624]: `def remaining_list_usd(self)`
- **method `PersistentBudget.require_tail`** [L626-636]: `def require_tail(self, tail_usd)` - Fail closed, before reserving a call, unless enough of the hard
- **method `PersistentBudget.reserve`** [L638-654]: `def reserve(self, prompt_text, protect_tail_usd=0.0)`
- **method `PersistentBudget.release_unstarted`** [L656-658]: `def release_unstarted(self)`
- **method `PersistentBudget.record`** [L660-665]: `def record(self, token_usage)`
- **class `RuntimeCache`** [L668-790]
- **method `RuntimeCache.__init__`** [L669-671]: `def __init__(self, store, *, stage, provider, model)`
- **method `RuntimeCache.lookup`** [L673-679]: `def lookup(self, cache_key)`
- **method `RuntimeCache.put`** [L681-683]: `def put(self, cache_key, result)`
- **method `RuntimeCache.execute`** [L685-790]: `def execute(self, identity, prompt_text, model, call, *, stage, metadata, budget=None, protect_tail_usd=0.0, on_dispatched=None, on_received=None)`

