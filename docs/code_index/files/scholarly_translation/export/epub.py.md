# `scholarly_translation/export/epub.py`

- Source: [scholarly_translation/export/epub.py](../../../../../scholarly_translation/export/epub.py)
- Kind: python
- Lines: 582

## Module docstring

> Translated EPUB export (Session X).

## Imports

### Internal (repo files)

- `from ..sources.epub_archive import EpubArchiveError, HEADING_TAGS, INLINE_LINK_TAG, MATH_CLOSE, MATH_OPEN, MEDIA_TAGS, WALK_VERSION, block_text, chapter_body, local_tag, open_validated_archive, parse_xml, resolve_package, resolve_reading_order, text_blocks` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 38, via relative)
- `from .common import ExportError, validate_translations_mapping` -> [scholarly_translation/export/common.py](common.py.md) (line 55, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 56, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 57, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 27)
- `copy` (lines 29)
- `dataclasses` (lines 35)
- `io` (lines 30)
- `itertools` (lines 31)
- `re` (lines 32)
- `unicodedata` (lines 33)
- `xml` (lines 36)
- `zipfile` (lines 34)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 53, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 271, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 12, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 13, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 561, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 23, import)

## Top-level constants

- `SCHEMA`
- `_LINE_START_RE`
- `_LRM`
- `_MATH_TOKEN_RE`
- `_MOVED_LINK_TEXT`
- `_SENTENCE_END_RE`
- `_SIGN_RE`
- `_WORD_RE`

## Classes and functions

- **function `extract_epub_structure`** [L62-120]: `def extract_epub_structure(path_or_bytes, walk: int = WALK_VERSION) -> dict` - Discover translatable blocks directly from an EPUB's own spine
- **class `EpubExportResult`** [L124-127] decorators: @dataclass
- **function `_set_rtl_attributes`** [L130-138]: `def _set_rtl_attributes(root) -> None` - Direction and language of the active target-language pack (Hebrew: rtl/he).
- **function `_fill`** [L145-156]: `def _fill(el, text, inserts) -> None` - Make ``el`` hold ``text`` with each ``(start, end, child)`` standing for ``text[start:end]``.
- **function `_line_breaks`** [L159-171]: `def _line_breaks(el, walk) -> list` - How many ``<br>`` stand between each two text lines of the block; 0 is a line end of the file itself.
- **function `_with_breaks`** [L174-182]: `def _with_breaks(text, breaks) -> str` - ``text`` with a line break only where the block has one. Where the lines are not those of the
- **function `_hold_signs`** [L192-199]: `def _hold_signs(line) -> str` - A sign that opens the line (")", "¿’": a novel's mark of who speaks) and a row of signs keep
- **function `_targets`** [L202-207]: `def _targets(link) -> list` - The elements inside ``link`` that other links may point to, emptied, as inserts for :func:`_fill`.
- **function `_link_span`** [L210-226]: `def _link_span(el, link, translated_text)` - Where ``link``'s own words stand in the translation (a note number, an unchanged name), or
- **function `_apply_translation_to_element`** [L229-299]: `def _apply_translation_to_element(el, translated_text: str, node: dict, unit_id: str, limitations: list, walk: int) -> None` - Substitute ``el``'s content with ``translated_text``.
- **function `export_epub`** [L302-354]: `def export_epub(path_or_bytes, epub_structure, translations, emptied=()) -> EpubExportResult` - Rebuild the EPUB at ``path_or_bytes`` with translated Hebrew text
- **function `_map_canonical_units_to_epub_units`** [L357-424]: `def _map_canonical_units_to_epub_units(structure: dict, epub_structure: dict)` - Positionally match the canonical schema-2 ``document_structure``'s
- **function `_walk_of`** [L427-431]: `def _walk_of(structure: dict) -> int` - The block walk that produced ``structure``: a job saved before walk 2 keeps its own.
- **function `export_epub_from_document_structure`** [L434-495]: `def export_epub_from_document_structure(path_or_bytes, structure, translations) -> EpubExportResult` - Export a translated EPUB from the *canonical* schema-2
- **function `_split_across_blocks`** [L498-530]: `def _split_across_blocks(text, block_texts)` - Spread a merged unit's translation over its EPUB blocks: ``(parts, exact)``.
- **function `_rewrite_package_language`** [L533-546]: `def _rewrite_package_language(raw: bytes) -> bytes` - Set ``dc:language`` to ``he`` in the package document, since the
- **function `_rewrite_chapter`** [L549-582]: `def _rewrite_chapter(raw: bytes, nodes: list, units_by_node_id: dict, translations: dict, limitations: list, walk: int, emptied=frozenset())`

