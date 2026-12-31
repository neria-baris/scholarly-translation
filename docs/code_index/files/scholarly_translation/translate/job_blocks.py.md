# `scholarly_translation/translate/job_blocks.py`

- Source: [scholarly_translation/translate/job_blocks.py](../../../../../scholarly_translation/translate/job_blocks.py)
- Kind: python
- Lines: 337

## Module docstring

> User-decided blocks for automation jobs (contract: audit/contracts/user_decided_blocks.md).

## Imports

### Internal (repo files)

- `from . import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 14, via relative)
- `from .chapter_pipeline import DEFAULT_STORY_WORDS, KEEPER_MAX_OUTPUT_TOKENS, keeper_output_cap, resolve_keeper_role` -> [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 15, via relative)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 16, via relative)
- `from ..budget.runtime_controls import RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 17, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `json` (lines 10)
- `math` (lines 11)
- `time` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 42, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 750, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 38, import)
- [tests/learning/test_learning_salvage.py](../../tests/learning/test_learning_salvage.py.md) (line 262, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 19, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 16, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 11, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 15, import)

## Top-level constants

- `AUTO_ACCEPT_BELOW_USD`
- `AUTO_ACCEPT_MAX_STREAK`
- `AUTO_RETRY_DELAYS`
- `SHORT_STORY_WORDS`
- `_BUDGET_PHRASES`
- `_CROSS_QA_STAGE`
- `_NAME_TABLE_STAGE`
- `_NOTEBOOK_STAGE`
- `_SKIP_VISION_LABEL`
- `_VISION_STAGE`

## Classes and functions

- **class `BlockDecisionError(ValueError)`** [L39-40]
- **function `_option`** [L43-49]: `def _option(option_id, label, value=None, input_kind=None)`
- **function `_usd`** [L52-53]: `def _usd(value)`
- **function `_keeper_limit`** [L56-60]: `def _keeper_limit(job)`
- **function `_unresolved_anomaly`** [L63-65]: `def _unresolved_anomaly(status)`
- **function `_budget_options`** [L68-74]: `def _budget_options(status, needed=0.0)`
- **function `diagnose`** [L77-179]: `def diagnose(job, store, journal)` - Return None when nothing blocks the job, else a dict with ``kind``,
- **function `_auto_row`** [L182-191]: `def _auto_row(job, completed)` - The automatic decisions at the end of ``job["decisions"]`` that form one row: no step was
- **function `auto_decision`** [L194-214]: `def auto_decision(job, store, journal)` - The option to apply without asking, or None when the user must decide.
- **function `auto_retry_delay`** [L217-220]: `def auto_retry_delay(job)` - Seconds to wait before resending after the automatic decision just recorded.
- **function `_reset_stuck`** [L223-235]: `def _reset_stuck(job, journal, stage=None, store=None, identity=None)`
- **function `_reopen_skipped`** [L238-259]: `def _reopen_skipped(job, journal, stage=None, identity=None)` - Undo the "keeper skipped" bookkeeping for exactly the steps ``_reset_stuck``
- **function `_reopen_failed_keeper`** [L262-265]: `def _reopen_failed_keeper(job, journal)` - Let the keeper run again (under the new setting) for a chapter whose keeper
- **function `store_has_task`** [L268-273]: `def store_has_task(store, job_id)`
- **function `apply_decision`** [L276-337]: `def apply_decision(job, store, journal, option_id, value=None, auto=False)` - Apply one offered option. Mutates and returns ``job`` (caller persists).

