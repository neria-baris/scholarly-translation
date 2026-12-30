# `scholarly_translation/export/epub.py`

- Source: [scholarly_translation/export/epub.py](../../../../../scholarly_translation/export/epub.py)
- Kind: python
- Lines: 532

## Module docstring

> Translated EPUB export (Session X).

## Imports

### Internal (repo files)

- `from ..sources.epub_archive import EpubArchiveError, HEADING_TAGS, INLINE_LINK_TAG, MATH_CLOSE, MATH_OPEN, MEDIA_TAGS, WALK_VERSION, block_text, chapter_body, local_tag, open_validated_archive, parse_xml, resolve_package, resolve_reading_order, text_blocks` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 37, via relative)
- `from .common import ExportError, validate_translations_mapping` -> [scholarly_translation/export/common.py](common.py.md) (line 54, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 55, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 56, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 27)
- `copy` (lines 29)
- `dataclasses` (lines 34)
- `io` (lines 30)
- `itertools` (lines 31)
- `re` (lines 32)
- `xml` (lines 35)
- `zipfile` (lines 33)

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
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 273, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 12, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 541, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 23, import)

## Top-level constants

- `SCHEMA`
- `_MATH_TOKEN_RE`
- `_MOVED_LINK_TEXT`

## Classes and functions

- **function `extract_epub_structure`** [L61-119]: `def extract_epub_structure(path_or_bytes, walk: int = WALK_VERSION) -> dict` - Discover translatable blocks directly from an EPUB's own spine
- **class `EpubExportResult`** [L123-126] decorators: @dataclass
- **function `_set_rtl_attributes`** [L129-137]: `def _set_rtl_attributes(root) -> None` - Direction and language of the active target-language pack (Hebrew: rtl/he).
- **function `_fill`** [L144-155]: `def _fill(el, text, inserts) -> None` - Make ``el`` hold ``text`` with each ``(start, end, child)`` standing for ``text[start:end]``.
- **function `_targets`** [L158-163]: `def _targets(link) -> list` - The elements inside ``link`` that other links may point to, emptied, as inserts for :func:`_fill`.
- **function `_link_span`** [L166-182]: `def _link_span(el, link, translated_text)` - Where ``link``'s own words stand in the translation (a note number, an unchanged name), or
- **function `_apply_translation_to_element`** [L185-249]: `def _apply_translation_to_element(el, translated_text: str, node: dict, unit_id: str, limitations: list) -> None` - Substitute ``el``'s content with ``translated_text``.
- **function `export_epub`** [L252-304]: `def export_epub(path_or_bytes, epub_structure, translations, emptied=()) -> EpubExportResult` - Rebuild the EPUB at ``path_or_bytes`` with translated Hebrew text
- **function `_map_canonical_units_to_epub_units`** [L307-374]: `def _map_canonical_units_to_epub_units(structure: dict, epub_structure: dict)` - Positionally match the canonical schema-2 ``document_structure``'s
- **function `_walk_of`** [L377-381]: `def _walk_of(structure: dict) -> int` - The block walk that produced ``structure``: a job saved before walk 2 keeps its own.
- **function `export_epub_from_document_structure`** [L384-445]: `def export_epub_from_document_structure(path_or_bytes, structure, translations) -> EpubExportResult` - Export a translated EPUB from the *canonical* schema-2
- **function `_split_across_blocks`** [L448-480]: `def _split_across_blocks(text, block_texts)` - Spread a merged unit's translation over its EPUB blocks: ``(parts, exact)``.
- **function `_rewrite_package_language`** [L483-496]: `def _rewrite_package_language(raw: bytes) -> bytes` - Set ``dc:language`` to ``he`` in the package document, since the
- **function `_rewrite_chapter`** [L499-532]: `def _rewrite_chapter(raw: bytes, nodes: list, units_by_node_id: dict, translations: dict, limitations: list, walk: int, emptied=frozenset())`

