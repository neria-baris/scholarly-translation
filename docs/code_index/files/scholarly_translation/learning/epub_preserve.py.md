# `scholarly_translation/learning/epub_preserve.py`

- Source: [scholarly_translation/learning/epub_preserve.py](../../../../../scholarly_translation/learning/epub_preserve.py)
- Kind: python
- Lines: 454

## Module docstring

> Apply accepted learning edits to a retained EPUB without flattening its DOM.

## Imports

### Internal (repo files)

- `from ..sources.epub_archive import BLOCK_TAGS, EpubArchiveError, block_text, local_tag, open_validated_archive, parse_xml, resolve_package, resolve_reading_order` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 18, via relative)
- `from ..sources import epub_archive` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 22, via relative)
- `from .contracts import LearningError, require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 23, via relative)
- `from .export import _recap, _validate` -> [scholarly_translation/learning/export.py](export.py.md) (line 24, via relative)
- `from .importer import _split_paragraph` -> [scholarly_translation/learning/importer.py](importer.py.md) (line 25, via relative)
- `from .render import render_chunk` -> [scholarly_translation/learning/render.py](render.py.md) (line 26, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
- `copy` (lines 9)
- `hashlib` (lines 10)
- `io` (lines 11)
- `posixpath` (lines 12)
- `re` (lines 13)
- `urllib` (lines 15)
- `xml` (lines 16)
- `zipfile` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/service.py](service.py.md) (line 929, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 13, import)

## Top-level constants

- `_EPUB`
- `_FOREIGN_STYLE`
- `_IMPORT_ID`
- `_XHTML`

## Classes and functions

- **function `_mapping`** [L35-36]: `def _mapping(condition, message)`
- **function `_tag`** [L39-40]: `def _tag(element)`
- **function `_slots`** [L43-62]: `def _slots(element)` - Text slots in itertext order, excluding comments/PI but retaining tails.
- **function `_documents`** [L65-97]: `def _documents(archive, paths)`
- **function `_normalized_coordinates`** [L100-113]: `def _normalized_coordinates(block)` - Map each normalized character to its original half-open text interval.
- **function `_block_parts`** [L116-128]: `def _block_parts(block, *, heading=False)`
- **function `_import_mapping`** [L131-154]: `def _import_mapping(units, blocks)`
- **function `_translation_mapping`** [L157-202]: `def _translation_mapping(units, blocks)` - Unique sequential match of whole target blocks, with no fuzzy matching.
- **function `_foreign`** [L205-210]: `def _foreign(text, language)`
- **function `_new_id`** [L213-220]: `def _new_id(prefix, identifiers)`
- **function `_insert_slot`** [L223-236]: `def _insert_slot(owner, attribute, start, end, replacement, parents)`
- **function `_link_ancestor`** [L239-245]: `def _link_ancestor(owner, attribute, parents)`
- **function `_apply_edit`** [L248-265]: `def _apply_edit(block, start, end, element, parents)`
- **function `_fragment_link`** [L268-271]: `def _fragment_link(from_path, to_path, fragment)`
- **function `_note`** [L274-284]: `def _note(edit, language, note_id, back_href)`
- **function `_recap_elements`** [L287-305]: `def _recap_elements(recap, pairs, items, language, notes)`
- **function `_safe_recap_anchor`** [L308-314]: `def _safe_recap_anchor(element, parents)`
- **function `_build`** [L317-435]: `def _build(raw, source, plans, prepared, session, catalog, include_meanings)`
- **function `build_preserved_epub`** [L438-454]: `def build_preserved_epub(raw, source, plans, prepared, session, catalog, *, include_meanings=True)` - Return an EPUB retaining original assets, or an explicit mapping error.

