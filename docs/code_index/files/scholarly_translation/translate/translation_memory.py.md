# `scholarly_translation/translate/translation_memory.py`

- Source: [scholarly_translation/translate/translation_memory.py](../../../../../scholarly_translation/translate/translation_memory.py)
- Kind: python
- Lines: 163

## Module docstring

> Exact source-bound, human-approved translation memory.

## Imports

### Internal (repo files)

- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 10, via relative)
- `from ..core.source_reading import fingerprint, integer, nonempty, sha, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 11, via relative)
- `from .glossary import GlossaryError, validate_resolution` -> [scholarly_translation/translate/glossary.py](glossary.py.md) (line 12, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 13, via relative)
- `from ..core.segmentation import _UNIT_FIELDS` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 67, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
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

- [scholarly_translation/__main__.py](../__main__.py.md) (line 379, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 380, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 20, import)

## Top-level constants

- `SCHEMA_VERSION`
- `STAGE`
- `_ENTRY_FIELDS`

## Classes and functions

- **class `MemoryError(ValueError)`** [L26-27] - Invalid translation-memory contract input; messages exclude supplied source text.
- **function `_require`** [L30-32]: `def _require(condition, message)`
- **function `new_store`** [L35-36]: `def new_store()`
- **function `validate_memory`** [L39-91]: `def validate_memory(data)`
- **function `_validate_resolution`** [L94-98]: `def _validate_resolution(resolution, unit)`
- **function `_binding_hash`** [L101-102]: `def _binding_hash(unit, structure)`
- **function `remember`** [L105-141]: `def remember(store, structure, unit_id, resolution, target_text, actor, actor_kind, reason)` - Add a manually supplied, explicitly human-approved target text.
- **function `lookup`** [L144-163]: `def lookup(store, structure, unit_id, resolution)` - Exact reuse lookup: miss|reusable|stale_dependencies|needs_human with reasons.

