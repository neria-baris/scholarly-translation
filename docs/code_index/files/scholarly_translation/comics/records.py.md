# `scholarly_translation/comics/records.py`

- Source: [scholarly_translation/comics/records.py](../../../../../scholarly_translation/comics/records.py)
- Kind: python
- Lines: 248

## Module docstring

> COMIC data spine (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `hashlib` (lines 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/model.py](model.py.md) (line 17, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 40, import)
- [tests/comics/test_comic_chain.py](../../tests/comics/test_comic_chain.py.md) (line 6, import)
- [tests/comics/test_comic_detect.py](../../tests/comics/test_comic_detect.py.md) (line 7, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)
- [tests/comics/test_comic_model.py](../../tests/comics/test_comic_model.py.md) (line 12, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 21, import)
- [tests/comics/test_comic_records.py](../../tests/comics/test_comic_records.py.md) (line 5, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 8, import)
- [tests/comics/test_comic_typeset.py](../../tests/comics/test_comic_typeset.py.md) (line 7, import)

## Top-level constants

- `COMIC_SCHEMA`
- `GENDERS`
- `KINDS`
- `LAYOUT_STYLES`
- `ORIGINS`
- `PAGE_STATUSES`
- `TRANSLATION_STATUSES`

## Classes and functions

- **class `ComicRecordError(ValueError)`** [L21-22] - A comic record does not match the schema.
- **function `page_id`** [L25-26]: `def page_id(index: int) -> str`
- **function `region_id`** [L29-30]: `def region_id(page_index: int, number: int) -> str`
- **function `image_sha256`** [L33-34]: `def image_sha256(data: bytes) -> str`
- **function `_fail`** [L37-38]: `def _fail(path, message)`
- **function `_int`** [L41-44]: `def _int(value, path)`
- **function `validate_box`** [L47-55]: `def validate_box(box, path='bbox', width=None, height=None)`
- **function `validate_interior`** [L58-79]: `def validate_interior(interior, path='interior')`
- **function `validate_candidate`** [L82-101]: `def validate_candidate(candidate, path='candidate', width=None, height=None)`
- **function `new_region`** [L104-120]: `def new_region(candidate, page_index, number, **fields)` - Region from a detection candidate; recognition fields come from ``fields``.
- **function `mirror_region`** [L123-135]: `def mirror_region(region, width)` - Copy of ``region`` with its bbox and interior mirrored left-right on a page ``width``
- **function `wordless`** [L138-141]: `def wordless(source_text)` - No word to translate: punctuation, numbers, or lettering that cannot be read (the reader
- **function `validate_region`** [L144-180]: `def validate_region(region, path='region', width=None, height=None)`
- **function `new_page`** [L183-186]: `def new_page(index, source_name, image_bytes, width, height)`
- **function `validate_page`** [L189-209]: `def validate_page(page, path='page')`
- **function `new_notebook`** [L212-213]: `def new_notebook()`
- **function `validate_notebook`** [L216-231]: `def validate_notebook(notebook, path='notebook')`
- **function `new_comic`** [L234-236]: `def new_comic(comic_id, source_language, target_language)`
- **function `validate_comic`** [L239-248]: `def validate_comic(comic)`

