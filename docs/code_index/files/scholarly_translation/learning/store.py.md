# `scholarly_translation/learning/store.py`

- Source: [scholarly_translation/learning/store.py](../../../../../scholarly_translation/learning/store.py)
- Kind: python
- Lines: 366

## Module docstring

> Small local filesystem store for language learning state (LEARN builder A).

## Imports

### Internal (repo files)

- `from .contracts import check_id, POLICY_VERSION, new_learner, prepared_hash, require, validate_learner, validate_session, validate_source, validate_generated, validate_recap, session_is_active` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 20, via relative)
- `from .frontmatter import validate_skip` -> [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 148, via relative) (inside a function)
- `from .catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](catalog.py.md) (line 278, via relative) (inside a function)
- `from .planner import plan_book` -> [scholarly_translation/learning/planner.py](planner.py.md) (line 279, via relative) (inside a function)
- `from .frontmatter import passthrough` -> [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 286, via relative) (inside a function)
- `from .state import apply_completion` -> [scholarly_translation/learning/state.py](state.py.md) (line 330, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `copy` (lines 12)
- `datetime` (lines 13)
- `json` (lines 14)
- `os` (lines 15)
- `pathlib` (lines 18)
- `threading` (lines 16)
- `uuid` (lines 17)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/service.py](service.py.md) (line 28, import)
- [tests/learning/test_learning_parallel.py](../../tests/learning/test_learning_parallel.py.md) (line 15, import)
- [tests/learning/test_learning_store.py](../../tests/learning/test_learning_store.py.md) (line 9, import)

## Top-level constants

- none

## Classes and functions

- **function `_atomic_write`** [L35-42]: `def _atomic_write(path, data)`
- **function `_read_json`** [L45-47]: `def _read_json(path)`
- **function `frozen_learner`** [L50-54]: `def frozen_learner(learner)`
- **class `LearningStore`** [L57-366]
- **method `LearningStore.__init__`** [L58-62]: `def __init__(self, root)`
- **method `LearningStore._source_path`** [L65-66]: `def _source_path(self, book_id)`
- **method `LearningStore._learner_path`** [L68-69]: `def _learner_path(self, language)`
- **method `LearningStore._session_path`** [L71-72]: `def _session_path(self, session_id)`
- **method `LearningStore._prepared_path`** [L74-75]: `def _prepared_path(self, session_id)`
- **method `LearningStore._receipt_path`** [L77-78]: `def _receipt_path(self, completion_id)`
- **method `LearningStore._pending_dir`** [L80-81]: `def _pending_dir(self)`
- **method `LearningStore._apply_txn`** [L84-91]: `def _apply_txn(self, txn)`
- **method `LearningStore._replay_pending`** [L93-103]: `def _replay_pending(self)`
- **method `LearningStore.save_source`** [L106-115]: `def save_source(self, source)`
- **method `LearningStore.delete_source`** [L117-120]: `def delete_source(self, book_id)` - Remove a source no session references (the service checks that).
- **method `LearningStore.get_source`** [L122-125]: `def get_source(self, book_id)`
- **method `LearningStore.get_learner`** [L128-136]: `def get_learner(self, language='fr')`
- **method `LearningStore.save_learner`** [L138-142]: `def save_learner(self, learner)`
- **method `LearningStore.create_session`** [L145-177]: `def create_session(self, source, learner, *, skip_initial_chapters=0)` - Claim a distinct book and freeze the current committed baseline.
- **method `LearningStore._read_learner_locked`** [L179-204]: `def _read_learner_locked(self, language)`
- **method `LearningStore.starting_learner`** [L206-208]: `def starting_learner(self, learner)` - Opening state for a new book; active books retain their own snapshots.
- **method `LearningStore._release`** [L210-213]: `def _release(self, learner, session)`
- **method `LearningStore.get_session`** [L215-218]: `def get_session(self, session_id)`
- **method `LearningStore.list_sessions`** [L220-229]: `def list_sessions(self, language=None)`
- **method `LearningStore.update_session`** [L231-242]: `def update_session(self, session)`
- **method `LearningStore.abandon_session`** [L244-259]: `def abandon_session(self, session_id)` - Release a stopped book without recording exposures or completion.
- **method `LearningStore.save_prepared`** [L262-307]: `def save_prepared(self, session_id, chunks, recaps)`
- **method `LearningStore.get_prepared`** [L309-316]: `def get_prepared(self, session_id)`
- **method `LearningStore.save_cursor`** [L319-326]: `def save_cursor(self, session_id, cursor)`
- **method `LearningStore.complete_book`** [L329-366]: `def complete_book(self, session_id, expected_prepared_hash, completion_id)`

