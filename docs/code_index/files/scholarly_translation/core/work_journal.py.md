# `scholarly_translation/core/work_journal.py`

- Source: [scholarly_translation/core/work_journal.py](../../../../../scholarly_translation/core/work_journal.py)
- Kind: python
- Lines: 306

## Module docstring

> Durable per-job step journal for resumable automated chapter processing.

## Imports

### Internal (repo files)

- `from .source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 26, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 18)
- `contextlib` (lines 22)
- `datetime` (lines 23)
- `json` (lines 20)
- `pathlib` (lines 24)
- `sqlite3` (lines 21)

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
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 528, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 35, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 52, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 20, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 18, import)
- [tests/core/test_work_journal.py](../../tests/core/test_work_journal.py.md) (line 5, import)
- [tests/learning/test_learning_controls.py](../../tests/learning/test_learning_controls.py.md) (line 11, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 19, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 18, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 16, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 15, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 25, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 18, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 23, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 13, import)

## Top-level constants

- `RAW_RESULT_FIELDS`
- `SCHEMA_VERSION`

## Classes and functions

- **class `WorkJournalError(ValueError)`** [L32-33] - Sanitized, fail-closed journal error.
- **class `StepCorruptionError(WorkJournalError)`** [L36-37]
- **function `_now`** [L40-41]: `def _now()`
- **function `step_identity`** [L44-51]: `def step_identity(*, job_id, role, stage, model, call_output_cap, prompt_text, dependencies)` - Deterministic step identity: distinct prompt text, role, stage, model,
- **class `WorkJournal`** [L54-306]
- **method `WorkJournal.__init__`** [L55-79]: `def __init__(self, path, create=True)`
- **method `WorkJournal.close`** [L81-84]: `def close(self)`
- **method `WorkJournal.__enter__`** [L86-87]: `def __enter__(self)`
- **method `WorkJournal.__exit__`** [L89-90]: `def __exit__(self, *exc)`
- **method `WorkJournal._transaction`** [L93-103]: `def _transaction(self)` decorators: @contextmanager
- **method `WorkJournal._init_schema`** [L105-114]: `def _init_schema(self)`
- **method `WorkJournal._check_schema`** [L116-133]: `def _check_schema(self)`
- **method `WorkJournal.plan_step`** [L135-150]: `def plan_step(self, identity, *, job_id, role, stage, model, call_output_cap, prompt_text, dependencies)` - Idempotent: planning an identity that already exists returns its
- **method `WorkJournal.get`** [L152-154]: `def get(self, identity)`
- **method `WorkJournal.status_of`** [L156-158]: `def status_of(self, identity)`
- **method `WorkJournal._require_status`** [L160-168]: `def _require_status(self, identity, allowed)`
- **method `WorkJournal.mark_dispatched`** [L170-173]: `def mark_dispatched(self, identity, event_id=None)`
- **method `WorkJournal.receive_reused`** [L175-178]: `def receive_reused(self, identity, raw)` - A proven local cache result required no provider dispatch.
- **method `WorkJournal.reset_unstarted`** [L180-183]: `def reset_unstarted(self, identity)`
- **method `WorkJournal.mark_unknown`** [L185-195]: `def mark_unknown(self, identity)` - The dispatched call's outcome was lost (exception/crash before a
- **method `WorkJournal.mark_received`** [L197-207]: `def mark_received(self, identity, raw: dict)`
- **method `WorkJournal.read_raw`** [L209-219]: `def read_raw(self, identity)`
- **method `WorkJournal.mark_validated`** [L221-228]: `def mark_validated(self, identity, validated: dict)`
- **method `WorkJournal.read_validated`** [L230-235]: `def read_validated(self, identity)`
- **method `WorkJournal.mark_completed`** [L237-240]: `def mark_completed(self, identity)`
- **method `WorkJournal.reopen_failed_received`** [L242-250]: `def reopen_failed_received(self, identity)` - A failed step whose provider response was preserved returns to
- **method `WorkJournal.note_rejection`** [L252-256]: `def note_rejection(self, identity, code)` - Record which validator code (fingerprint) last rejected this step's saved
- **method `WorkJournal.rejection_code`** [L258-260]: `def rejection_code(self, identity)`
- **method `WorkJournal.reset_for_retry`** [L262-273]: `def reset_for_retry(self, identity)` - Explicit user decision only: a failed or outcome-unknown step may be
- **method `WorkJournal.mark_failed`** [L275-283]: `def mark_failed(self, identity, error)`
- **method `WorkJournal.pause`** [L285-290]: `def pause(self, job_id)`
- **method `WorkJournal.resume`** [L292-297]: `def resume(self, job_id)`
- **method `WorkJournal.is_paused`** [L299-301]: `def is_paused(self, job_id)`
- **method `WorkJournal.job_steps`** [L303-306]: `def job_steps(self, job_id)`

