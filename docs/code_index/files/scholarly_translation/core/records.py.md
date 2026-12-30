# `scholarly_translation/core/records.py`

- Source: [scholarly_translation/core/records.py](../../../../../scholarly_translation/core/records.py)
- Kind: python
- Lines: 328

## Module docstring

> Validated record types for documents, pages and segments.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `dataclasses` (lines 8)
- `hashlib` (lines 10)
- `math` (lines 11)
- `re` (lines 12)
- `typing` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 13, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 10, import)
- [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 15, import)
- [scholarly_translation/core/store.py](store.py.md) (line 9, import)
- [scholarly_translation/sources/epub_extract.py](../sources/epub_extract.py.md) (line 30, import)
- [scholarly_translation/sources/ocr.py](../sources/ocr.py.md) (line 18, import)
- [scholarly_translation/sources/pdf_extract.py](../sources/pdf_extract.py.md) (line 16, import)
- [tests/_long_docs_synth.py](../../tests/_long_docs_synth.py.md) (line 5, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 18, import)
- [tests/core/test_data_spine.py](../../tests/core/test_data_spine.py.md) (line 11, import)
- [tests/core/test_skeleton.py](../../tests/core/test_skeleton.py.md) (line 21, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 342, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 21, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 20, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 13, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 27, import)

## Top-level constants

- `SCHEMA_VERSION`

## Classes and functions

- **class `RecordValidationError(ValueError)`** [L17-18] - Raised when a loaded or constructed record violates the record contract.
- **function `_require_nonempty_id`** [L21-23]: `def _require_nonempty_id(value: str, field_name: str) -> None`
- **function `_require_positive_int`** [L26-28]: `def _require_positive_int(value: int, field_name: str) -> None`
- **class `Segment`** [L32-122] decorators: @dataclass(frozen=True)
- **method `Segment.__post_init__`** [L49-88]: `def __post_init__(self) -> None`
- **method `Segment.to_dict`** [L90-102]: `def to_dict(self) -> dict`
- **method `Segment.from_dict`** [L105-122]: `def from_dict(data: dict) -> 'Segment'` decorators: @staticmethod
- **class `Page`** [L126-216] decorators: @dataclass(frozen=True)
- **method `Page.__post_init__`** [L135-184]: `def __post_init__(self) -> None`
- **method `Page.to_dict`** [L186-195]: `def to_dict(self) -> dict`
- **method `Page.from_dict`** [L198-216]: `def from_dict(data: dict) -> 'Page'` decorators: @staticmethod
- **class `Document`** [L220-328] decorators: @dataclass(frozen=True)
- **method `Document.__post_init__`** [L234-280]: `def __post_init__(self) -> None`
- **method `Document.to_dict`** [L282-296]: `def to_dict(self) -> dict`
- **method `Document.from_dict`** [L299-328]: `def from_dict(data: dict) -> 'Document'` decorators: @staticmethod

