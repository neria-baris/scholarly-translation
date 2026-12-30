# `scholarly_translation/translate/context_strategy.py`

- Source: [scholarly_translation/translate/context_strategy.py](../../../../../scholarly_translation/translate/context_strategy.py)
- Kind: python
- Lines: 304

## Module docstring

> Session D: semantic-unit, chapter-aware translation context selection.

## Imports

### Internal (repo files)

- `from ..budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 30, via relative)
- `from ..core.source_reading import text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 31, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 28)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 15, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 44, import)
- [scholarly_translation/translate/translation.py](translation.py.md) (line 19, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 7, import)
- [tests/sources/test_long_docs_input.py](../../tests/sources/test_long_docs_input.py.md) (line 12, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 18, import)

## Top-level constants

- `CHAPTER_KINDS`
- `CONTEXT_POLICY_VERSION`
- `DEFAULT_HEADROOM_FRACTION`
- `_TARGET_MARKER_TEXT`

## Classes and functions

- **function `estimate_tokens`** [L45-55]: `def estimate_tokens(text: str) -> int` - Conservative, deterministic token estimate for budget-fit checks.
- **function `available_chapter_token_budget`** [L58-70]: `def available_chapter_token_budget(capabilities, headroom_fraction=DEFAULT_HEADROOM_FRACTION) -> int` - Usable input budget left for chapter/context source text.
- **function `structure_index`** [L73-78]: `def structure_index(structure)` - ``(unit_id -> its link, node_id -> node)``, for many lookups in one structure.
- **function `find_enclosing_chapter_node`** [L81-102]: `def find_enclosing_chapter_node(structure, unit, index=None)` - Nearest ``chapter``/``part`` ancestor node of ``unit``.
- **function `chapter_node_span`** [L105-122]: `def chapter_node_span(structure, chapter_node)` - Ordered nodes making up ``chapter_node``'s own extent.
- **function `chapter_unit_ids`** [L125-131]: `def chapter_unit_ids(structure, chapter_nodes)` - Real translation unit ids intersecting ``chapter_nodes``, in document order.
- **function `_unit_segment`** [L134-138]: `def _unit_segment(unit, role)`
- **function `_node_segment`** [L141-146]: `def _node_segment(nodes, role)`
- **function `_whole_chapter_segments`** [L155-175]: `def _whole_chapter_segments(structure, unit, span_nodes)`
- **function `_bounded_fallback_segments`** [L178-236]: `def _bounded_fallback_segments(structure, unit, limit_tokens=None, chapter_unit_ids_pool=None)` - Target unit plus as much adjacent original source as fits.
- **function `_segment_page_ids`** [L239-249]: `def _segment_page_ids(structure, segments)`
- **function `plan_context`** [L252-304]: `def plan_context(structure, unit, capabilities=None, headroom_fraction=None)` - Resolve the Session D context decision and segments for ``unit``.

