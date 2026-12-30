# `scholarly_translation/sources/epub_archive.py`

- Source: [scholarly_translation/sources/epub_archive.py](../../../../../scholarly_translation/sources/epub_archive.py)
- Kind: python
- Lines: 308

## Module docstring

> Shared, defensive EPUB-archive-reading primitives.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 16)
- `posixpath` (lines 18)
- `urllib` (lines 20)
- `xml` (lines 21)
- `zipfile` (lines 19)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/export/epub.py](../export/epub.py.md) (line 36, import)
- [scholarly_translation/learning/epub_preserve.py](../learning/epub_preserve.py.md) (line 18, import)
- [scholarly_translation/learning/epub_preserve.py](../learning/epub_preserve.py.md) (line 22, import)
- [scholarly_translation/sources/epub_extract.py](epub_extract.py.md) (line 26, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 24, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 297, import)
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
- `XHTML_MEDIA_TYPES`
- `_OPS_TYPE`
- `_SUBSCRIPT`
- `_SUPERSCRIPT`

## Classes and functions

- **class `EpubArchiveError(Exception)`** [L43-51] - Raised for any invalid, encrypted, oversized or malformed EPUB
- **method `EpubArchiveError.__init__`** [L49-51]: `def __init__(self, message: str, code=None)`
- **function `local_tag`** [L54-55]: `def local_tag(tag: str) -> str`
- **function `parse_xml`** [L58-65]: `def parse_xml(content: bytes)`
- **function `archive_path`** [L68-75]: `def archive_path(base: str, reference: str) -> str`
- **function `open_validated_archive`** [L78-89]: `def open_validated_archive(path_or_bytes) -> zipfile.ZipFile`
- **function `resolve_package`** [L92-108]: `def resolve_package(archive: zipfile.ZipFile)`
- **function `encrypted_paths`** [L111-115]: `def encrypted_paths(archive: zipfile.ZipFile) -> set`
- **function `math_text`** [L125-159]: `def math_text(el) -> str` - Readable one-line Unicode form of a MathML element (alttext when given).
- **function `block_text`** [L162-179]: `def block_text(el) -> str` - Block text with every inline MathML element replaced by ⟦readable form⟧,
- **function `resolve_spine`** [L182-199]: `def resolve_spine(archive: zipfile.ZipFile, package, base: str) -> list` - Return ordered, validated chapter archive paths for the package's
- **function `_manifest_xhtml`** [L206-215]: `def _manifest_xhtml(package, base: str) -> list` - Manifest XHTML items as (item, archive_path) in manifest order.
- **function `_ncx_order`** [L218-242]: `def _ncx_order(archive, package, base: str) -> list`
- **function `_nav_order`** [L245-268]: `def _nav_order(archive, package, base: str) -> tuple` - Return (ordered toc link paths, nav document path or None).
- **function `resolve_reading_order`** [L271-308]: `def resolve_reading_order(archive: zipfile.ZipFile, package, base: str) -> tuple` - Return ``(chapter_paths, fallback)``. ``fallback`` is ``None`` when the

