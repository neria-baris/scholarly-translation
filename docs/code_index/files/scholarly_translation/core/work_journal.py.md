# `scholarly_translation/core/work_journal.py`

- Source: [scholarly_translation/core/work_journal.py](../../../../../scholarly_translation/core/work_journal.py)
- Kind: python
- Lines: 318

## Module docstring

> Durable per-job step journal for resumable automated chapter processing.

## Imports

### Internal (repo files)

- `from .source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 27, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 18)
- `contextlib` (lines 23)
- `datetime` (lines 24)
- `json` (lines 20)
- `pathlib` (lines 25)
- `sqlite3` (lines 21)
- `threading` (lines 22)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 47, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 541, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 40, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 49, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 20, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 18, import)
- [tests/core/test_work_journal.py](../../tests/core/test_work_journal.py.md) (line 5, import)
- [tests/learning/test_learning_controls.py](../../tests/learning/test_learning_controls.py.md) (line 11, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 19, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 18, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 17, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 15, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 25, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 18, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 12, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 12, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 23, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 13, import)

## Top-level constants

- `RAW_RESULT_FIELDS`
- `SCHEMA_VERSION`
- `_WRITE_LOCKS`

## Classes and functions

- **class `WorkJournalError(ValueError)`** [L38-39] - Sanitized, fail-closed journal error.
- **class `StepCorruptionError(WorkJournalError)`** [L42-43]
- **function `_now`** [L46-47]: `def _now()`
- **function `step_identity`** [L50-57]: `def step_identity(*, job_id, role, stage, model, call_output_cap, prompt_text, dependencies)` - Deterministic step identity: distinct prompt text, role, stage, model,
- **class `WorkJournal`** [L60-318]
- **method `WorkJournal.__init__`** [L61-85]: `def __init__(self, path, create=True)`
- **method `WorkJournal.close`** [L87-90]: `def close(self)`
- **method `WorkJournal.__enter__`** [L92-93]: `def __enter__(self)`
- **method `WorkJournal.__exit__`** [L95-96]: `def __exit__(self, *exc)`
- **method `WorkJournal._transaction`** [L99-110]: `def _transaction(self)` decorators: @contextmanager
- **method `WorkJournal._init_schema`** [L112-121]: `def _init_schema(self)`
- **method `WorkJournal._check_schema`** [L123-140]: `def _check_schema(self)`
- **method `WorkJournal.plan_step`** [L142-157]: `def plan_step(self, identity, *, job_id, role, stage, model, call_output_cap, prompt_text, dependencies)` - Idempotent: planning an identity that already exists returns its
- **method `WorkJournal.get`** [L159-161]: `def get(self, identity)`
- **method `WorkJournal.status_of`** [L163-165]: `def status_of(self, identity)`
- **method `WorkJournal._require_status`** [L167-175]: `def _require_status(self, identity, allowed)`
- **method `WorkJournal.mark_dispatched`** [L177-180]: `def mark_dispatched(self, identity, event_id=None)`
- **method `WorkJournal.receive_reused`** [L182-185]: `def receive_reused(self, identity, raw)` - A proven local cache result required no provider dispatch.
- **method `WorkJournal.reset_unstarted`** [L187-190]: `def reset_unstarted(self, identity)`
- **method `WorkJournal.mark_unknown`** [L192-202]: `def mark_unknown(self, identity)` - The dispatched call's outcome was lost (exception/crash before a
- **method `WorkJournal.mark_received`** [L204-214]: `def mark_received(self, identity, raw: dict)`
- **method `WorkJournal.read_raw`** [L216-226]: `def read_raw(self, identity)`
- **method `WorkJournal.mark_validated`** [L228-235]: `def mark_validated(self, identity, validated: dict)`
- **method `WorkJournal.read_validated`** [L237-242]: `def read_validated(self, identity)`
- **method `WorkJournal.mark_completed`** [L244-247]: `def mark_completed(self, identity)`
- **method `WorkJournal.reopen_failed_received`** [L249-257]: `def reopen_failed_received(self, identity)` - A failed step whose provider response was preserved returns to
- **method `WorkJournal.note_rejection`** [L259-263]: `def note_rejection(self, identity, code)` - Record which validator code (fingerprint) last rejected this step's saved
- **method `WorkJournal.rejection_code`** [L265-267]: `def rejection_code(self, identity)`
- **method `WorkJournal.reset_for_retry`** [L269-280]: `def reset_for_retry(self, identity)` - Explicit user decision only: a failed or outcome-unknown step may be
- **method `WorkJournal.mark_failed`** [L282-290]: `def mark_failed(self, identity, error)`
- **method `WorkJournal.pause`** [L292-297]: `def pause(self, job_id)`
- **method `WorkJournal.resume`** [L299-304]: `def resume(self, job_id)`
- **method `WorkJournal.is_paused`** [L306-308]: `def is_paused(self, job_id)`
- **method `WorkJournal.count`** [L310-313]: `def count(self, job_id, *statuses)` - How many of the job's steps are in one of ``statuses`` (without loading their answers).
- **method `WorkJournal.job_steps`** [L315-318]: `def job_steps(self, job_id)`

