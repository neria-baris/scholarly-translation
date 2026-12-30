# `scholarly_translation/sources/epub_extract.py`

- Source: [scholarly_translation/sources/epub_extract.py](../../../../../scholarly_translation/sources/epub_extract.py)
- Kind: python
- Lines: 189

## Module docstring

> Digital-text EPUB extraction: pure archive/XHTML-block extraction into
> Document records, mirroring pdf_extract.py's Document/Page construction
> pattern for the new non-geometric "digital-text" source-evidence origin
> (see audit/contracts/session_epub_digital_text_schema.md).

## Imports

### Internal (repo files)

- `from .epub_archive import BLOCK_TAGS, EpubArchiveError, archive_path, block_text, encrypted_paths, local_tag, open_validated_archive, parse_xml, resolve_package, resolve_reading_order` -> [scholarly_translation/sources/epub_archive.py](epub_archive.py.md) (line 26, via relative)
- `from ..core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../core/records.py.md) (line 30, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 31, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 19)
- `hashlib` (lines 21)
- `io` (lines 22)
- `pathlib` (lines 23)
- `typing` (lines 24)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 18, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 46, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 8, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 18, import)
- [tests/sources/test_long_docs_input.py](../../tests/sources/test_long_docs_input.py.md) (line 14, import)

## Top-level constants

- `SOURCE_KIND`
- `STAGE_ID`
- `STAGE_VERSION`
- `TAG_NODE_KIND`

## Classes and functions

- **class `EpubExtractionError(Exception)`** [L56-64] - Raised for invalid, empty, encrypted or malformed EPUB input. Never carries page content.
- **method `EpubExtractionError.__init__`** [L62-64]: `def __init__(self, message: str, code=None)`
- **function `_require_positive_int`** [L67-69]: `def _require_positive_int(value, name: str) -> None`
- **function `_read_bytes`** [L72-86]: `def _read_bytes(path_or_bytes) -> bytes`
- **function `_source_uri`** [L89-92]: `def _source_uri(path_or_bytes, file_hash: str) -> str`
- **function `extract_epub`** [L95-189]: `def extract_epub(path_or_bytes, language: str, document_version: int = 1) -> Document` - Extract an EPUB's own spine/XHTML block structure into a schema-3

