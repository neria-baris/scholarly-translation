# `tests/learning/test_learning_parallel.py`

- Source: [tests/learning/test_learning_parallel.py](../../../../../tests/learning/test_learning_parallel.py)
- Kind: python
- Lines: 338

## Module docstring

> Parallel learning through real local service/store, with offline fake adapters.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, validate_session` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 12, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 14, via unique basename)
- `from scholarly_translation.learning.store import LearningStore` -> [scholarly_translation/learning/store.py](../../scholarly_translation/learning/store.py.md) (line 15, via unique basename)

### External (third-party)

- none

### Standard library

- `concurrent` (lines 3)
- `copy` (lines 2)
- `dataclasses` (lines 4)
- `json` (lines 5)
- `pathlib` (lines 6)
- `tempfile` (lines 7)
- `threading` (lines 8)
- `unittest` (lines 9, 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_integration import configuration, is_lesson, _prompt_block, lesson_reply, source` (line 16): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`
- `from learning.test_learning_multilingual import butterfly_book, ProposalAdapter` (line 17): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_multilingual.py`
- `from learning.test_learning_dictionary import EntryAdapter` (line 232): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_dictionary.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `PluralAdapter(ProposalAdapter)`** [L20-30]
- **method `PluralAdapter.generate`** [L21-30]: `def generate(self, prompt, model)`
- **class `ParallelLearningTests(unittest.TestCase)`** [L33-334]
- **method `ParallelLearningTests.setUp`** [L34-40]: `def setUp(self)`
- **method `ParallelLearningTests.start`** [L42-44]: `def start(self, book, adapter=None)`
- **method `ParallelLearningTests.complete`** [L46-47]: `def complete(self, session)`
- **test `ParallelLearningTests.test_both_completion_orders_accumulate_and_freeze_sibling`** [L49-78]: `def test_both_completion_orders_accumulate_and_freeze_sibling(self)`
- **test `ParallelLearningTests.test_progress_dictionary_and_archive_cover_each_active_book`** [L80-98]: `def test_progress_dictionary_and_archive_cover_each_active_book(self)`
- **test `ParallelLearningTests.test_languages_can_prepare_and_complete_independently`** [L100-113]: `def test_languages_can_prepare_and_complete_independently(self)`
- **test `ParallelLearningTests.test_paused_sibling_resumes_after_completion_and_restart`** [L115-127]: `def test_paused_sibling_resumes_after_completion_and_restart(self)`
- **test `ParallelLearningTests.test_abandon_releases_only_its_own_session_and_rejects_resume`** [L129-140]: `def test_abandon_releases_only_its_own_session_and_rejects_resume(self)`
- **test `ParallelLearningTests.test_new_book_uses_completed_words_while_older_book_keeps_its_baseline`** [L142-153]: `def test_new_book_uses_completed_words_while_older_book_keeps_its_baseline(self)`
- **test `ParallelLearningTests.test_legacy_single_active_book_migrates_before_sibling_completion`** [L155-168]: `def test_legacy_single_active_book_migrates_before_sibling_completion(self)`
- **test `ParallelLearningTests.test_crash_between_session_and_job_checkpoint_reconstructs_baseline`** [L170-182]: `def test_crash_between_session_and_job_checkpoint_reconstructs_baseline(self)`
- **test `ParallelLearningTests.test_duplicate_and_delete_guards_apply_to_all_active_sessions`** [L184-194]: `def test_duplicate_and_delete_guards_apply_to_all_active_sessions(self)`
- **test `ParallelLearningTests.test_parallel_store_creation_and_stale_revision_guard`** [L196-205]: `def test_parallel_store_creation_and_stale_revision_guard(self)`
- **test `ParallelLearningTests.test_completion_transaction_recovery_retains_sibling`** [L207-218]: `def test_completion_transaction_recovery_retains_sibling(self)`
- **test `ParallelLearningTests.test_corrupt_baseline_rejected`** [L220-229]: `def test_corrupt_baseline_rejected(self)`
- **test `ParallelLearningTests.test_dictionary_dedup_uses_starting_history_not_sibling_completion`** [L231-242]: `def test_dictionary_dedup_uses_starting_history_not_sibling_completion(self)`
- **method `ParallelLearningTests._background_preparations`** [L244-304]: `def _background_preparations(self, second_language)`
- **test `ParallelLearningTests.test_different_language_background_jobs_are_independent`** [L306-307]: `def test_different_language_background_jobs_are_independent(self)`
- **test `ParallelLearningTests.test_same_language_background_jobs_share_baseline_and_merge_completion`** [L309-311]: `def test_same_language_background_jobs_share_baseline_and_merge_completion(self)`
- **test `ParallelLearningTests.test_same_definition_with_forms_in_another_order_is_one_definition`** [L313-334]: `def test_same_definition_with_forms_in_another_order_is_one_definition(self)`

