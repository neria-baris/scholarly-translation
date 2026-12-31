# `scholarly_translation/learning/catalog.py`

- Source: [scholarly_translation/learning/catalog.py](../../../../../scholarly_translation/learning/catalog.py)
- Kind: python
- Lines: 64

## Module docstring

> Load the deterministic, explicit language learning catalogs (LEARN builder A).

## Imports

### Internal (repo files)

- `from .contracts import LearningError, DEFAULT_LEVELS, SUPPORTED_LANGUAGE_CODES, validate_catalog` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 8, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `copy` (lines 5)
- `json` (lines 4)
- `pathlib` (lines 6)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/install_check.py](install_check.py.md) (line 6, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 15, import)
- [scholarly_translation/learning/store.py](store.py.md) (line 278, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 840, import)
- [tests/learning/test_learning_arabic.py](../../tests/learning/test_learning_arabic.py.md) (line 3, import)
- [tests/learning/test_learning_catalog_v2.py](../../tests/learning/test_learning_catalog_v2.py.md) (line 6, import)
- [tests/learning/test_learning_cumulative.py](../../tests/learning/test_learning_cumulative.py.md) (line 14, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 10, import)
- [tests/learning/test_learning_generation.py](../../tests/learning/test_learning_generation.py.md) (line 99, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 13, import)
- [tests/learning/test_learning_open_vocabulary.py](../../tests/learning/test_learning_open_vocabulary.py.md) (line 6, import)
- [tests/learning/test_learning_planner.py](../../tests/learning/test_learning_planner.py.md) (line 6, import)

## Top-level constants

- `WORDLIST_DIR`
- `_CATALOG_FILES`
- `_DATA_DIR`

## Classes and functions

- **function `load_catalog`** [L22-64]: `def load_catalog(language='fr', *, version=None)` - Load and validate the catalog for ``language``; pure, read-only.

