# `tests/learning/test_learning_integration.py`

- Source: [tests/learning/test_learning_integration.py](../../../../../tests/learning/test_learning_integration.py)
- Kind: python
- Lines: 330

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, fixture_source, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 9, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.settings import build_configuration` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.planner import replan_chunk` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 12, via unique basename)
- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 13, via unique basename)
- `from scholarly_translation.learning.controls import learning_model_selection` -> [scholarly_translation/learning/controls.py](../../scholarly_translation/learning/controls.py.md) (line 206, via unique basename) (inside a function)
- `from scholarly_translation.learning.controls import auto_context_chars` -> [scholarly_translation/learning/controls.py](../../scholarly_translation/learning/controls.py.md) (line 228, via unique basename) (inside a function)
- `from scholarly_translation.learning.contracts import unwrap_json_fence` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 241, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `json` (lines 1)
- `pathlib` (lines 3)
- `tempfile` (lines 4)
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

- **function `configuration`** [L16-17]: `def configuration()`
- **function `source`** [L20-26]: `def source(book_id='book-one', chapters=1)`
- **function `_prompt_block`** [L29-31]: `def _prompt_block(prompt, label)`
- **function `is_lesson`** [L34-35]: `def is_lesson(prompt)`
- **function `lesson_reply`** [L38-49]: `def lesson_reply(prompt, model)` - A valid grammar lesson grounded in the supplied chapter (fake provider).
- **class `Adapter`** [L52-82]
- **method `Adapter.__init__`** [L53-56]: `def __init__(self, service, fail=False, pause=False)`
- **method `Adapter.factory`** [L58-60]: `def factory(self, role, request)`
- **method `Adapter.generate`** [L62-82]: `def generate(self, prompt, model)`
- **class `LearningIntegrationTests(unittest.TestCase)`** [L85-330]
- **method `LearningIntegrationTests.setUp`** [L86-94]: `def setUp(self)`
- **method `LearningIntegrationTests.prepare`** [L96-97]: `def prepare(self)`
- **test `LearningIntegrationTests.test_read_completion_continuity_and_idempotency`** [L99-123]: `def test_read_completion_continuity_and_idempotency(self)`
- **test `LearningIntegrationTests.test_rename_changes_display_title_only`** [L125-136]: `def test_rename_changes_display_title_only(self)`
- **test `LearningIntegrationTests.test_delete_unused_book_removes_its_files`** [L138-144]: `def test_delete_unused_book_removes_its_files(self)`
- **test `LearningIntegrationTests.test_delete_refuses_active_book_and_hides_completed_one`** [L146-156]: `def test_delete_refuses_active_book_and_hides_completed_one(self)`
- **test `LearningIntegrationTests.test_invalid_answer_is_retried_automatically_with_a_fresh_call`** [L158-171]: `def test_invalid_answer_is_retried_automatically_with_a_fresh_call(self)`
- **test `LearningIntegrationTests.test_automatic_retry_stops_at_one_dollar_of_failures`** [L173-180]: `def test_automatic_retry_stops_at_one_dollar_of_failures(self)`
- **test `LearningIntegrationTests.test_automatic_retry_stops_after_ten_in_a_row`** [L182-190]: `def test_automatic_retry_stops_after_ten_in_a_row(self)`
- **test `LearningIntegrationTests.test_pause_cancels_a_waiting_automatic_retry`** [L192-199]: `def test_pause_cancels_a_waiting_automatic_retry(self)`
- **test `LearningIntegrationTests.test_budget_failure_waits_for_the_user`** [L201-203]: `def test_budget_failure_waits_for_the_user(self)`
- **test `LearningIntegrationTests.test_reasoning_level_adds_output_headroom`** [L205-225]: `def test_reasoning_level_adds_output_headroom(self)`
- **test `LearningIntegrationTests.test_automatic_limits_size_context_and_grow_after_cut_off_answer`** [L227-238]: `def test_automatic_limits_size_context_and_grow_after_cut_off_answer(self)`
- **test `LearningIntegrationTests.test_fenced_json_reply_is_accepted`** [L240-245]: `def test_fenced_json_reply_is_accepted(self)`
- **test `LearningIntegrationTests.test_invalid_edit_preserves_state_and_replay_never_resends`** [L247-255]: `def test_invalid_edit_preserves_state_and_replay_never_resends(self)`
- **test `LearningIntegrationTests.test_pause_restart_and_resume_only_pending_chunk`** [L257-269]: `def test_pause_restart_and_resume_only_pending_chunk(self)`
- **test `LearningIntegrationTests.test_budget_stop_preserves_independent_book_and_duplicate_guard`** [L271-282]: `def test_budget_stop_preserves_independent_book_and_duplicate_guard(self)`
- **test `LearningIntegrationTests.test_effort_carries_into_next_book`** [L284-291]: `def test_effort_carries_into_next_book(self)`
- **test `LearningIntegrationTests.test_completed_dispatch_replays_after_lost_service_checkpoint`** [L293-310]: `def test_completed_dispatch_replays_after_lost_service_checkpoint(self)`
- **test `LearningIntegrationTests.test_orphan_slot_requires_explicit_budget_then_recovers`** [L312-320]: `def test_orphan_slot_requires_explicit_budget_then_recovers(self)`
- **test `LearningIntegrationTests.test_stopped_book_can_be_abandoned_without_learning_advancement`** [L322-330]: `def test_stopped_book_can_be_abandoned_without_learning_advancement(self)`

