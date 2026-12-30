# `tests/learning/test_learning_state.py`

- Source: [tests/learning/test_learning_state.py](../../../../../tests/learning/test_learning_state.py)
- Kind: python
- Lines: 149

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, new_learner, prepared_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 5, via unique basename)
- `from scholarly_translation.learning.state import apply_completion` -> [scholarly_translation/learning/state.py](../../scholarly_translation/learning/state.py.md) (line 6, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 3)
- `tempfile` (lines 2)
- `unittest` (lines 1)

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

- `LANGUAGE`

## Classes and functions

- **function `_generated_chunk`** [L11-20]: `def _generated_chunk(plan_id='plan-one', content_hash='hash-one', item_ids=('fr-est',))`
- **function `_recap`** [L23-28]: `def _recap(chapter_id='chapter-one', chunk_hashes=('hash-one',), item_ids=('fr-est',))`
- **function `_ready_session`** [L31-39]: `def _ready_session(learner, book_id='book-one', chunk_ids=('plan-one',), prep_hash='irrelevant')`
- **function `_ready_scenario`** [L42-48]: `def _ready_scenario()`
- **class `LearningTests(unittest.TestCase)`** [L64-149]
- **method `LearningTests.setUp`** [L65-67]: `def setUp(self)`
- **test `LearningTests.test_apply_completion_commits_items_and_increments_revision`** [L69-81]: `def test_apply_completion_commits_items_and_increments_revision(self)`
- **test `LearningTests.test_apply_completion_rejects_stale_base_revision`** [L84-89]: `def test_apply_completion_rejects_stale_base_revision(self)`
- **test `LearningTests.test_apply_completion_rejects_non_ready_session`** [L92-97]: `def test_apply_completion_rejects_non_ready_session(self)`
- **test `LearningTests.test_apply_completion_requires_full_recap_coverage`** [L100-106]: `def test_apply_completion_requires_full_recap_coverage(self)`
- **test `LearningTests.test_apply_completion_rejects_prepared_hash_mismatch`** [L109-114]: `def test_apply_completion_rejects_prepared_hash_mismatch(self)`
- **test `LearningTests.test_apply_completion_rejects_reused_completion_id_in_learner_history`** [L117-124]: `def test_apply_completion_rejects_reused_completion_id_in_learner_history(self)`
- **test `LearningTests.test_apply_completion_continuity_second_book_unions_and_increments`** [L127-149]: `def test_apply_completion_continuity_second_book_unions_and_increments(self)`

