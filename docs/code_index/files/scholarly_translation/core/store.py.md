# `scholarly_translation/core/store.py`

- Source: [scholarly_translation/core/store.py](../../../../../scholarly_translation/core/store.py)
- Kind: python
- Lines: 43

## Module docstring

> Atomic JSON persistence for Document records.

## Imports

### Internal (repo files)

- `from .records import Document, RecordValidationError` -> [scholarly_translation/core/records.py](records.py.md) (line 9, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `hashlib` (lines 4)
- `json` (lines 5)
- `os` (lines 6)
- `pathlib` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 14, import)
- [scholarly_translation/core/document_state.py](document_state.py.md) (line 26, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 27, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 13, import)
- [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 16, import)
- [scholarly_translation/export/epub.py](../export/epub.py.md) (line 55, import)
- [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 23, import)
- [scholarly_translation/sources/epub_extract.py](../sources/epub_extract.py.md) (line 31, import)
- [scholarly_translation/sources/pdf_extract.py](../sources/pdf_extract.py.md) (line 18, import)
- [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 13, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 36, import)
- [scholarly_translation/translate/translation_memory.py](../translate/translation_memory.py.md) (line 13, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 35, import)
- [tests/core/test_data_spine.py](../../tests/core/test_data_spine.py.md) (line 12, import)
- [tests/core/test_skeleton.py](../../tests/core/test_skeleton.py.md) (line 27, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 17, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 23, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 16, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 15, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 30, import)

## Top-level constants

- none

## Classes and functions

- **function `deterministic_id`** [L12-20]: `def deterministic_id(*parts: str) -> str` - Stable ID derived from source identity/version/page/segment identity.
- **function `save_document`** [L23-30]: `def save_document(document: Document, path: Path) -> None` - Write document as JSON, replacing any existing file atomically.
- **function `load_document`** [L33-43]: `def load_document(path: Path) -> Document` - Read and validate a document JSON file. Raises RecordValidationError on invalid data.

