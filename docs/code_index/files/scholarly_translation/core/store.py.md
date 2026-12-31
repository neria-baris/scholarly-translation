# `scholarly_translation/core/store.py`

- Source: [scholarly_translation/core/store.py](../../../../../scholarly_translation/core/store.py)
- Kind: python
- Lines: 15

## Module docstring

> Deterministic IDs for source records.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `hashlib` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/core/document_state.py](document_state.py.md) (line 26, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 27, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 13, import)
- [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 16, import)
- [scholarly_translation/export/epub.py](../export/epub.py.md) (line 58, import)
- [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 23, import)
- [scholarly_translation/sources/epub_extract.py](../sources/epub_extract.py.md) (line 31, import)
- [scholarly_translation/sources/pdf_extract.py](../sources/pdf_extract.py.md) (line 18, import)
- [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 13, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 29, import)
- [tests/core/test_skeleton.py](../../tests/core/test_skeleton.py.md) (line 9, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 23, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 28, import)

## Top-level constants

- none

## Classes and functions

- **function `deterministic_id`** [L7-15]: `def deterministic_id(*parts: str) -> str` - Stable ID derived from source identity/version/page/segment identity.

