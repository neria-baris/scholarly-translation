# `scholarly_translation/learning/state.py`

- Source: [scholarly_translation/learning/state.py](../../../../../scholarly_translation/learning/state.py)
- Kind: python
- Lines: 106

## Module docstring

> Pure learner-state transition for the single "קראתי" completion event.

## Imports

### Internal (repo files)

- `from .contracts import check_id, prepared_hash, require, validate_generated, validate_learner, validate_recap, validate_session, session_is_active` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 10, via relative)
- `from .vocabulary import merge_vocabulary` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 81, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `copy` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/store.py](store.py.md) (line 330, import)
- [tests/learning/test_learning_state.py](../../tests/learning/test_learning_state.py.md) (line 6, import)
- [tests/learning/test_learning_store.py](../../tests/learning/test_learning_store.py.md) (line 178, import)

## Top-level constants

- none

## Classes and functions

- **function `apply_completion`** [L22-106]: `def apply_completion(learner, session, generated_chunks, recaps, *, completion_id, completed_at, remaining_active_book_id=None)` - Apply one exactly-once completion; pure, returns (LearnerState, CompletionReceipt).

