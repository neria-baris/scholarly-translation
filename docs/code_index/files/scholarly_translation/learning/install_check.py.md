# `scholarly_translation/learning/install_check.py`

- Source: [scholarly_translation/learning/install_check.py](../../../../../scholarly_translation/learning/install_check.py)
- Kind: python
- Lines: 23

## Module docstring

> Read-only installation check; never creates a service or contacts providers.

## Imports

### Internal (repo files)

- `from .catalog import WORDLIST_DIR, load_catalog` -> [scholarly_translation/learning/catalog.py](catalog.py.md) (line 6, via relative) (inside a function)
- `from .generation import _load_instructions` -> [scholarly_translation/learning/generation.py](generation.py.md) (line 7, via relative) (inside a function)
- `from .contracts import SUPPORTED_LANGUAGE_CODES` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 8, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 2)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/learning/test_learning_assets.py](../../tests/learning/test_learning_assets.py.md) (line 10, import)

## Top-level constants

- none

## Classes and functions

- **function `verify_learning_assets`** [L5-23]: `def verify_learning_assets()`

