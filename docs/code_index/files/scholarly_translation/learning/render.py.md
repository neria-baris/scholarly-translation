# `scholarly_translation/learning/render.py`

- Source: [scholarly_translation/learning/render.py](../../../../../scholarly_translation/learning/render.py)
- Kind: python
- Lines: 92

## Module docstring

> LEARN builder C: safe RTL HTML rendering for a prepared reading chunk.

## Imports

### Internal (repo files)

- `from .contracts import check_id, require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 12, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `html` (lines 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/epub_preserve.py](epub_preserve.py.md) (line 26, import)
- [scholarly_translation/learning/export.py](export.py.md) (line 18, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 27, import)
- [tests/learning/test_learning_render.py](../../tests/learning/test_learning_render.py.md) (line 5, import)

## Top-level constants

- `_NO_NEW_ITEMS_HE`

## Classes and functions

- **function `render_chunk`** [L17-54]: `def render_chunk(source_units, generated_chunk, support_mode)` - Returns one escaped HTML fragment string for the chunk's source units.
- **function `_render_occurrence`** [L57-72]: `def _render_occurrence(unit_id, index, edit, support_mode, language)`
- **function `render_recap`** [L75-92]: `def render_recap(chapter_recap)` - Escaped RTL HTML for a merged ChapterRecap; an honest Hebrew note if empty.

