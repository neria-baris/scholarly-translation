# `scholarly_translation/learning/planner.py`

- Source: [scholarly_translation/learning/planner.py](../../../../../scholarly_translation/learning/planner.py)
- Kind: python
- Lines: 183

## Module docstring

> Pure, deterministic chunk planning for language learning (LEARN builder A).

## Imports

### Internal (repo files)

- `from .contracts import MAX_CHUNK_CHARS, POLICY_VERSION, fingerprint, require, validate_catalog, validate_learner, validate_plan, validate_source` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 9, via relative)
- `from .frontmatter import validate_skip` -> [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 129, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `re` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/service.py](service.py.md) (line 21, import)
- [scholarly_translation/learning/store.py](store.py.md) (line 279, import)
- [tests/learning/test_learning_catalog_v2.py](../../tests/learning/test_learning_catalog_v2.py.md) (line 8, import)
- [tests/learning/test_learning_cumulative.py](../../tests/learning/test_learning_cumulative.py.md) (line 16, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 16, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 14, import)
- [tests/learning/test_learning_generation.py](../../tests/learning/test_learning_generation.py.md) (line 108, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 12, import)
- [tests/learning/test_learning_planner.py](../../tests/learning/test_learning_planner.py.md) (line 7, import)

## Top-level constants

- none

## Classes and functions

- **function `_level_by_id`** [L21-25]: `def _level_by_id(catalog, level_id)`
- **function `_chunk_units`** [L28-43]: `def _chunk_units(units)` - Group ordered units into whole-unit chunks bounded by MAX_CHUNK_CHARS.
- **function `_select_items`** [L46-72]: `def _select_items(introduced_ids, catalog, level_numeric, new_limit, review_limit, units)` - Common-first/prerequisite-respecting selection; stable tie-break by item_id.
- **function `_review_targets`** [L75-79]: `def _review_targets(review_ids, learner)`
- **function `_build_plan`** [L82-118]: `def _build_plan(source, chapter, chunk_index, units, learner, catalog, level, policy_version)`
- **function `plan_book`** [L121-142]: `def plan_book(source, learner, catalog, *, policy_version=POLICY_VERSION, skip_initial_chapters=0)` - Freeze chunk boundaries and provisional candidates for every chapter.
- **function `replan_chunk`** [L145-183]: `def replan_chunk(provisional_plan, projected_learner, catalog)` - Recompute the final plan right before generation using accepted earlier occurrences.

