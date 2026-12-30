# `scholarly_translation/learning/assets.py`

- Source: [scholarly_translation/learning/assets.py](../../../../../scholarly_translation/learning/assets.py)
- Kind: python
- Lines: 51

## Module docstring

> Durable immutable EPUB templates, separate from learning text/state.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, check_id, require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 10, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `hashlib` (lines 4)
- `json` (lines 5)
- `os` (lines 6)
- `pathlib` (lines 7)
- `uuid` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/service.py](service.py.md) (line 145, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 922, import)
- [tests/learning/test_learning_assets.py](../../tests/learning/test_learning_assets.py.md) (line 7, import)
- [tests/learning/test_learning_export_service.py](../../tests/learning/test_learning_export_service.py.md) (line 101, import)

## Top-level constants

- none

## Classes and functions

- **function `retain_epub`** [L13-35]: `def retain_epub(root, source, raw, *, kind='original')`
- **function `load_epub`** [L38-51]: `def load_epub(root, source)`

