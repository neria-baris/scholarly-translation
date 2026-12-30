# `tests/learning/test_learning_store.py`

- Source: [tests/learning/test_learning_store.py](../../../../../tests/learning/test_learning_store.py)
- Kind: python
- Lines: 213

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, fixture_source, prepared_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.store import LearningStore` -> [scholarly_translation/learning/store.py](../../scholarly_translation/learning/store.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.contracts import source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 65, via unique basename) (inside a function)
- `from scholarly_translation.learning.state import apply_completion` -> [scholarly_translation/learning/state.py](../../scholarly_translation/learning/state.py.md) (line 178, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `json` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 4)
- `unittest` (lines 3)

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

- **function `_chunk`** [L11-20]: `def _chunk(plan_id='plan-one', content_hash='hash-one')`
- **function `_recap`** [L23-27]: `def _recap(chunk_hashes=('hash-one',))`
- **class `LearningTests(unittest.TestCase)`** [L45-213]
- **method `LearningTests.setUp`** [L46-48]: `def setUp(self)`
- **test `LearningTests.test_completion_receipt_cannot_complete_another_book`** [L50-62]: `def test_completion_receipt_cannot_complete_another_book(self)`
- **test `LearningTests.test_missing_source_chapter_cannot_be_marked_ready`** [L64-77]: `def test_missing_source_chapter_cannot_be_marked_ready(self)`
- **test `LearningTests.test_save_source_is_immutable`** [L79-90]: `def test_save_source_is_immutable(self)`
- **test `LearningTests.test_get_learner_creates_default_once`** [L93-99]: `def test_get_learner_creates_default_once(self)`
- **test `LearningTests.test_create_session_allows_distinct_books_and_refuses_duplicate`** [L102-118]: `def test_create_session_allows_distinct_books_and_refuses_duplicate(self)`
- **test `LearningTests.test_save_prepared_marks_ready_only_on_full_coverage`** [L121-137]: `def test_save_prepared_marks_ready_only_on_full_coverage(self)`
- **test `LearningTests.test_complete_book_is_idempotent_and_rejects_stale_hash`** [L140-163]: `def test_complete_book_is_idempotent_and_rejects_stale_hash(self)`
- **test `LearningTests.test_complete_book_recovers_from_interrupted_transaction`** [L166-192]: `def test_complete_book_recovers_from_interrupted_transaction(self)`
- **test `LearningTests.test_path_containment_rejects_invalid_ids`** [L195-201]: `def test_path_containment_rejects_invalid_ids(self)`
- **test `LearningTests.test_cursor_does_not_advance_curriculum`** [L204-213]: `def test_cursor_does_not_advance_curriculum(self)`

