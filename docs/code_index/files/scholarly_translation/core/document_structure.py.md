# `scholarly_translation/core/document_structure.py`

- Source: [scholarly_translation/core/document_structure.py](../../../../../scholarly_translation/core/document_structure.py)
- Kind: python
- Lines: 1044

## Module docstring

> Logical document structure (schema 2): hierarchical nodes plus bounded
> semantic translation units built on resolved source readings.

## Imports

### Internal (repo files)

- `from .segmentation import _build_units_for_reading, _intersecting_anchors, _UNIT_FIELDS` -> [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 19, via relative)
- `from .source_reading import StructureError, build_readings, fingerprint, integer, nonempty, require, sha, strings, validate_candidate, validate_decision` -> [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 20, via relative)
- `from . import article_layout` -> [scholarly_translation/core/article_layout.py](article_layout.py.md) (line 24, via relative)
- `from .formal_checks import has_translatable_words` -> [scholarly_translation/core/formal_checks.py](formal_checks.py.md) (line 25, via relative)
- `from .store import deterministic_id` -> [scholarly_translation/core/store.py](store.py.md) (line 26, via relative)
- `from .segmentation import check_continuity` -> [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 947, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 13)
- `copy` (lines 15)
- `re` (lines 16)
- `statistics` (lines 17)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/core/article_layout.py](article_layout.py.md) (line 191, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 423, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 435, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 1632, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 47, import)
- [tests/core/test_cjk_structure.py](../../tests/core/test_cjk_structure.py.md) (line 10, import)
- [tests/core/test_cjk_structure.py](../../tests/core/test_cjk_structure.py.md) (line 11, import)
- [tests/core/test_indented_quotes.py](../../tests/core/test_indented_quotes.py.md) (line 8, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 10, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 17, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 20, import)

## Top-level constants

- `BODY_EDGE_LINES`
- `BODY_EDGE_SHARE`
- `DEFAULT_MAX_UNIT_WORDS`
- `NODE_KINDS`
- `QUOTE_ALIGN`
- `QUOTE_COLUMN_LINE`
- `QUOTE_INDENT`
- `QUOTE_MIN_LINES`
- `QUOTE_SMALL_TYPE`
- `SCHEMA_VERSION`
- `STAGE`
- `_BIBLIOGRAPHY_RE`
- `_CAPTION_RE`
- `_CJK_CHARACTER_RE`
- `_CJK_NUMBERED_HEADING_RE`
- `_CJK_SPACE_CJK_RE`
- `_EMPHASIS_DOTS_RE`
- `_FORMULA_RE`
- `_FORMULA_RELATIONS`
- `_HEADING_NUMBER_RE`
- `_HEADING_WORD_RE`
- `_JAPANESE_HEADING_RE`
- `_JAPANESE_SECTION_WORD_RE`
- `_LIST_RE`
- `_NODE_FIELDS`
- `_NOTE_RE`
- `_NUMBERED_HEADING_RE`
- `_PAGE_FURNITURE_RE`
- `_QUOTE_NEIGHBOUR_SKIP`
- `_QUOTE_PAIRS`
- `_READING_FIELDS`
- `_SCENE_BREAK_RE`
- `_SENTENCE_END_RE`
- `_SENTENCE_SPLIT_RE`
- `_UNIT_NODE_LINK_FIELDS`

## Classes and functions

- **function `_is_word_heading`** [L85-96]: `def _is_word_heading(stripped, word)` - "Chapter 3", "Part II: The War", "Section Methods" -- not a sentence that merely starts
- **function `_numbered_heading`** [L99-105]: `def _numbered_heading(stripped)` - The section number of a numbered heading, or None: the title must not start in lower case.
- **function `classify_line`** [L108-165]: `def classify_line(line: str)` - Return ``(kind, level)`` for one raw visual line using bounded,
- **function `_classified_lines`** [L168-180]: `def _classified_lines(text: str) -> list`
- **function `_page_layout`** [L183-200]: `def _page_layout(text: str, anchors) -> dict | None` - Line geometry of one page for paragraph reconstruction: per-line boxes by line start,
- **function `_merged_columns`** [L206-211]: `def _merged_columns(rows) -> bool` - Whether the page's extracted lines join two text columns side by side: Japanese
- **function `_body_left`** [L214-229]: `def _body_left(wide, height)` - The text column's left edge: the leftmost start shared by a real share of the wide
- **function `_own_rows`** [L242-250]: `def _own_rows(text: str, start: int, end: int, layout) -> list` - Located rows of the visual lines in ``text[start:end]`` that are lines of their own:
- **function `_quote_indent`** [L253-255]: `def _quote_indent(row, layout) -> bool`
- **function `_indented_block`** [L258-272]: `def _indented_block(rows, layout)` - ``(edge, strong)`` when paragraph lines ``rows`` are an indented block: at least two
- **function `_beside_block`** [L275-282]: `def _beside_block(rows, edge, layout) -> bool` - Whether something stands left of the block within its vertical span (a drop
- **function `_column_edge`** [L285-292]: `def _column_edge(edge, layout) -> bool` - Whether ``edge`` starts a text column rather than an indent: on a multi-column page
- **function `_set_off`** [L298-310]: `def _set_off(text: str, group, layout) -> bool` - Whether the block ``group`` has extra space above or below it, beyond the normal
- **function `_mark_indented_quotations`** [L313-339]: `def _mark_indented_quotations(text: str, groups: list, layout) -> list` - Retype paragraph groups that are indented block quotations as ``quotation``.
- **function `_overlaps_previous`** [L342-345]: `def _overlaps_previous(prev, row) -> bool` - Whether ``row`` overlaps ``prev`` vertically: a fragment of the same visual line
- **function `_continues_paragraph`** [L348-381]: `def _continues_paragraph(segment: str, cur, nxt, layout, prev=None) -> bool` - Whether the visual line ``nxt`` continues the paragraph whose current line is
- **function `_merge_paragraph_lines`** [L384-419]: `def _merge_paragraph_lines(text: str, raw: list, layout=None) -> list` - Reconstruct wrapped visual lines into one paragraph node when the next
- **function `_build_nodes_for_digital_text_reading`** [L422-461]: `def _build_nodes_for_digital_text_reading(reading: dict, previous_nodes) -> list` - Build nodes directly from the selected "digital-text" (EPUB) candidate's
- **function `_apply_layout_overrides`** [L464-498]: `def _apply_layout_overrides(text: str, overrides: dict, layout=None) -> list` - Classified lines with ARTICLE-NOTES layout overrides applied: an overridden line takes
- **function `_build_nodes_for_reading`** [L501-536]: `def _build_nodes_for_reading(reading: dict, previous_nodes, overrides=None) -> list`
- **function `_finalize_hierarchy`** [L539-572]: `def _finalize_hierarchy(nodes: list, previous_nodes: list) -> None` - Assign deterministic document order and nearest structural parent.
- **function `_build_unit_node_links`** [L575-587]: `def _build_unit_node_links(units: list, nodes: list) -> list`
- **function `_word_count`** [L590-599]: `def _word_count(text: str) -> int` - Deterministic size heuristic for spaced languages and Japanese.
- **function `_split_oversized`** [L602-619]: `def _split_oversized(text: str, start: int, end: int, max_words: int) -> list` - Split one span at the strongest available internal boundary (sentence
- **function `_group_spans_from_nodes`** [L622-646]: `def _group_spans_from_nodes(text: str, nodes: list, max_unit_words: int) -> list` - Group adjacent paragraph nodes toward the word-count target; any other
- **function `_validate_unit_policy`** [L649-656]: `def _validate_unit_policy(unit_policy)`
- **function `build_structure_v2`** [L659-790]: `def build_structure_v2(document, ocr_bundle=None, decisions=None, boundaries=None, previous=None, unit_policy=None, validate_any=None, validate_boundaries=None, continuity_check=None)`
- **function `_selected`** [L793-797]: `def _selected(reading)`
- **function `_validate_reading`** [L800-839]: `def _validate_reading(r, document_id, pdf_hash)`
- **function `_validate_node`** [L842-861]: `def _validate_node(n, index_readings, data)`
- **function `_validate_unit`** [L864-884]: `def _validate_unit(u, index_readings, data)`
- **function `_validate_snapshot`** [L885-937]: `def _validate_snapshot(readings, nodes, units, unit_node_links, continuity, data, continuity_check)`
- **function `validate_structure_v2`** [L940-1044]: `def validate_structure_v2(data, validate_legacy=None)` - Validate a current or historical schema-2 logical-structure snapshot.

