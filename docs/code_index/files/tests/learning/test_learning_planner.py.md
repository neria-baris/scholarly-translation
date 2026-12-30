# `tests/learning/test_learning_planner.py`

- Source: [tests/learning/test_learning_planner.py](../../../../../tests/learning/test_learning_planner.py)
- Kind: python
- Lines: 135

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 5, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError, fixture_source, new_learner` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.planner import plan_book, replan_chunk` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.contracts import source_hash, validate_source` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 15, via unique basename) (inside a function)
- `from scholarly_translation.learning.contracts import source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 44, via unique basename) (inside a function)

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

- `POLICY`

## Classes and functions

- **function `_long_source`** [L12-22]: `def _long_source(book_id='book-long', paragraph_len=1200, paragraph_count=4)`
- **class `LearningTests(unittest.TestCase)`** [L38-135]
- **method `LearningTests.setUp`** [L39-41]: `def setUp(self)`
- **test `LearningTests.test_common_relevant_opportunities_can_displace_absent_candidates`** [L43-49]: `def test_common_relevant_opportunities_can_displace_absent_candidates(self)`
- **test `LearningTests.test_plan_book_deterministic_same_input_same_plan`** [L51-58]: `def test_plan_book_deterministic_same_input_same_plan(self)`
- **test `LearningTests.test_plan_book_common_first_and_prerequisite_respected`** [L61-74]: `def test_plan_book_common_first_and_prerequisite_respected(self)`
- **test `LearningTests.test_plan_book_new_item_limit_on_short_and_long_chapters`** [L77-87]: `def test_plan_book_new_item_limit_on_short_and_long_chapters(self)`
- **test `LearningTests.test_plan_book_chunking_bounded_independent_of_chapter_length`** [L90-99]: `def test_plan_book_chunking_bounded_independent_of_chapter_length(self)`
- **test `LearningTests.test_plan_book_rejects_language_mismatch`** [L102-107]: `def test_plan_book_rejects_language_mismatch(self)`
- **test `LearningTests.test_replan_chunk_uses_projected_learner_for_recurrence`** [L110-125]: `def test_replan_chunk_uses_projected_learner_for_recurrence(self)`
- **test `LearningTests.test_replan_chunk_never_forces_skipped_candidate_into_new`** [L128-135]: `def test_replan_chunk_never_forces_skipped_candidate_into_new(self)`

