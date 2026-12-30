# `scholarly_translation/export/epub.py`

- Source: [scholarly_translation/export/epub.py](../../../../../scholarly_translation/export/epub.py)
- Kind: python
- Lines: 500

## Module docstring

> Translated EPUB export (Session X).

## Imports

### Internal (repo files)

- `from ..sources.epub_archive import BLOCK_TAGS, EpubArchiveError, HEADING_TAGS, INLINE_LINK_TAG, MATH_CLOSE, MATH_OPEN, MEDIA_TAGS, XHTML_MEDIA_TYPES, archive_path, block_text, encrypted_paths, local_tag, open_validated_archive, parse_xml, resolve_package, resolve_spine` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 36, via relative)
- `from .common import ExportError, validate_translations_mapping` -> [scholarly_translation/export/common.py](common.py.md) (line 54, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 55, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 56, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 27)
- `copy` (lines 29)
- `dataclasses` (lines 33)
- `io` (lines 30)
- `re` (lines 31)
- `xml` (lines 34)
- `zipfile` (lines 32)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 55, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 273, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 10, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 460, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 23, import)

## Top-level constants

- `SCHEMA`
- `_MATH_TOKEN_RE`

## Classes and functions

- **function `extract_epub_structure`** [L61-127]: `def extract_epub_structure(path_or_bytes) -> dict` - Discover translatable blocks directly from an EPUB's own spine
- **class `EpubExportResult`** [L131-134] decorators: @dataclass
- **function `_set_rtl_attributes`** [L137-145]: `def _set_rtl_attributes(root) -> None` - Direction and language of the active target-language pack (Hebrew: rtl/he).
- **function `_reinsert_math`** [L151-171]: `def _reinsert_math(el, translated_text, maths, node, unit_id, limitations)` - Replace each ⟦formula⟧ token of the translation, in order, with the
- **function `_apply_translation_to_element`** [L174-220]: `def _apply_translation_to_element(el, translated_text: str, node: dict, unit_id: str, limitations: list) -> None` - Substitute ``el``'s content with ``translated_text``.
- **function `export_epub`** [L223-275]: `def export_epub(path_or_bytes, epub_structure, translations, emptied=()) -> EpubExportResult` - Rebuild the EPUB at ``path_or_bytes`` with translated Hebrew text
- **function `_map_canonical_units_to_epub_units`** [L278-346]: `def _map_canonical_units_to_epub_units(structure: dict, epub_structure: dict)` - Positionally match the canonical schema-2 ``document_structure``'s
- **function `export_epub_from_document_structure`** [L349-410]: `def export_epub_from_document_structure(path_or_bytes, structure, translations) -> EpubExportResult` - Export a translated EPUB from the *canonical* schema-2
- **function `_split_across_blocks`** [L413-439]: `def _split_across_blocks(text, block_texts)` - Spread a merged unit's translation over its EPUB blocks: ``(parts, exact)``.
- **function `_rewrite_package_language`** [L442-455]: `def _rewrite_package_language(raw: bytes) -> bytes` - Set ``dc:language`` to ``he`` in the package document, since the
- **function `_rewrite_chapter`** [L458-500]: `def _rewrite_chapter(raw: bytes, nodes: list, units_by_node_id: dict, translations: dict, limitations: list, emptied=frozenset())`

