# `scholarly_translation/learning/vocabulary.py`

- Source: [scholarly_translation/learning/vocabulary.py](../../../../../scholarly_translation/learning/vocabulary.py)
- Kind: python
- Lines: 97

## Module docstring

> Bounded model proposals and persistent definitions; no model or file I/O.

## Imports

### Internal (repo files)

- `from .contracts import fingerprint, require, require_fields, validate_catalog` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 5, via relative)
- `from .contracts import DEFAULT_LEVELS` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 65, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `unicodedata` (lines 3)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/contracts.py](contracts.py.md) (line 184, import)
- [scholarly_translation/learning/contracts.py](contracts.py.md) (line 223, import)
- [scholarly_translation/learning/contracts.py](contracts.py.md) (line 315, import)
- [scholarly_translation/learning/generation.py](generation.py.md) (line 422, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 16, import)
- [scholarly_translation/learning/state.py](state.py.md) (line 81, import)
- [tests/learning/test_learning_arabic.py](../../tests/learning/test_learning_arabic.py.md) (line 5, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 15, import)
- [tests/learning/test_learning_open_vocabulary.py](../../tests/learning/test_learning_open_vocabulary.py.md) (line 9, import)

## Top-level constants

- `ITEM_FIELDS`
- `ORIGIN_FIELDS`

## Classes and functions

- **function `_normalized`** [L12-16]: `def _normalized(value, limit, *, empty=False)`
- **function `dynamic_id`** [L19-22]: `def dynamic_id(language, item)`
- **function `proposal_item`** [L25-47]: `def proposal_item(raw, language, level, frequency_seed=())`
- **function `validate_vocabulary`** [L50-69]: `def validate_vocabulary(vocabulary, language)`
- **function `merge_vocabulary`** [L72-83]: `def merge_vocabulary(vocabulary, chunks, language)`
- **function `effective_catalog`** [L86-97]: `def effective_catalog(base, vocabulary, chunks=())` - Merge frozen base and admitted definitions without mutating/redefining either.

