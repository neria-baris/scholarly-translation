# `scholarly_translation/sources/epub_archive.py`

- Source: [scholarly_translation/sources/epub_archive.py](../../../../../scholarly_translation/sources/epub_archive.py)
- Kind: python
- Lines: 427

## Module docstring

> Shared, defensive EPUB-archive-reading primitives.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 16)
- `html` (lines 21)
- `posixpath` (lines 18)
- `re` (lines 19)
- `urllib` (lines 22)
- `xml` (lines 23, 24)
- `zipfile` (lines 20)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/export/epub.py](../export/epub.py.md) (line 39, import)
- [scholarly_translation/learning/epub_preserve.py](../learning/epub_preserve.py.md) (line 18, import)
- [scholarly_translation/learning/epub_preserve.py](../learning/epub_preserve.py.md) (line 22, import)
- [scholarly_translation/sources/epub_extract.py](epub_extract.py.md) (line 26, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 27, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 305, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 158, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 21, import)

## Top-level constants

- `BLOCK_TAGS`
- `HEADING_TAGS`
- `INLINE_LINK_TAG`
- `MAX_ENTRIES`
- `MAX_ENTRY_BYTES`
- `MAX_TOTAL_BYTES`
- `MEDIA_TAGS`
- `NCX_MEDIA_TYPE`
- `WALK_VERSION`
- `XHTML_MEDIA_TYPES`
- `_BLOCK_LEVEL_TAGS`
- `_OPS_TYPE`
- `_SILENT_TAGS`
- `_SUBSCRIPT`
- `_SUPERSCRIPT`

## Classes and functions

- **class `EpubArchiveError(Exception)`** [L60-68] - Raised for any invalid, encrypted, oversized or malformed EPUB
- **method `EpubArchiveError.__init__`** [L66-68]: `def __init__(self, message: str, code=None)`
- **function `local_tag`** [L71-72]: `def local_tag(tag: str) -> str`
- **function `_reject_internal_subset`** [L75-77]: `def _reject_internal_subset(_name, _system_id, _public_id, has_internal_subset)`
- **function `_numeric_entity`** [L80-82]: `def _numeric_entity(match) -> bytes`
- **function `checked_xml`** [L85-100]: `def checked_xml(content: bytes) -> bytes` - ``content`` with HTML's named entities (``&nbsp;``) as numeric ones, once it is known to
- **function `parse_xml`** [L103-108]: `def parse_xml(content: bytes)`
- **function `archive_path`** [L111-118]: `def archive_path(base: str, reference: str) -> str`
- **function `open_validated_archive`** [L121-132]: `def open_validated_archive(path_or_bytes) -> zipfile.ZipFile`
- **function `resolve_package`** [L135-151]: `def resolve_package(archive: zipfile.ZipFile)`
- **function `encrypted_paths`** [L154-158]: `def encrypted_paths(archive: zipfile.ZipFile) -> set`
- **function `math_text`** [L168-202]: `def math_text(el) -> str` - Readable one-line Unicode form of a MathML element (alttext when given).
- **function `block_text`** [L205-227]: `def block_text(el, walk: int = 1) -> str` - Block text with every inline MathML element replaced by ⟦readable form⟧,
- **function `chapter_body`** [L230-235]: `def chapter_body(content: bytes) -> tuple` - ``(root, body)`` of a chapter file; ``(None, None)`` for a blank one, which holds no text.
- **function `text_blocks`** [L238-268]: `def text_blocks(body, walk: int = WALK_VERSION) -> list` - The chapter's nonempty text blocks in reading order: ``[(element, tag, text)]``, where
- **function `_holds_block`** [L271-272]: `def _holds_block(el) -> bool`
- **function `_wrap_loose_text`** [L275-298]: `def _wrap_loose_text(el) -> None` - Move each run of text and inline elements between the child blocks of ``el`` into a
- **function `resolve_spine`** [L301-318]: `def resolve_spine(archive: zipfile.ZipFile, package, base: str) -> list` - Return ordered, validated chapter archive paths for the package's
- **function `_manifest_xhtml`** [L325-334]: `def _manifest_xhtml(package, base: str) -> list` - Manifest XHTML items as (item, archive_path) in manifest order.
- **function `_ncx_order`** [L337-361]: `def _ncx_order(archive, package, base: str) -> list`
- **function `_nav_order`** [L364-387]: `def _nav_order(archive, package, base: str) -> tuple` - Return (ordered toc link paths, nav document path or None).
- **function `resolve_reading_order`** [L390-427]: `def resolve_reading_order(archive: zipfile.ZipFile, package, base: str) -> tuple` - Return ``(chapter_paths, fallback)``. ``fallback`` is ``None`` when the

