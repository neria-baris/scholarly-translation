# `scholarly_translation/sources/ocr.py`

- Source: [scholarly_translation/sources/ocr.py](../../../../../scholarly_translation/sources/ocr.py)
- Kind: python
- Lines: 279

## Module docstring

> Local Tesseract OCR fallback for image-only or failed-text pages.

## Imports

### Internal (repo files)

- `from ..core.records import Document` -> [scholarly_translation/core/records.py](../core/records.py.md) (line 18, via relative)

### External (third-party)

- `PIL` (lines 16)
- `pdfplumber` (lines 15)

### Standard library

- `__future__` (lines 6)
- `hashlib` (lines 8)
- `json` (lines 9)
- `math` (lines 10)
- `pathlib` (lines 12)
- `subprocess` (lines 11)
- `typing` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/sources/scanned_ocr.py](scanned_ocr.py.md) (line 26, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 8, import)

## Top-level constants

- `LANGUAGE_MAP`
- `LOW_CONFIDENCE_THRESHOLD`
- `RENDER_DPI`
- `SCHEMA_VERSION`
- `STAGE_ID`
- `STAGE_VERSION`
- `_TSV_HEADER`

## Classes and functions

- **function `_canonical_document_hash`** [L34-38]: `def _canonical_document_hash(document: Document) -> str`
- **function `_engine_version`** [L41-49]: `def _engine_version(tesseract_path: str, timeout: float) -> str`
- **function `_model_file_hash`** [L52-61]: `def _model_file_hash(tessdata_dir: Optional[str], tess_language: str) -> Optional[str]`
- **function `_render_page_image`** [L64-69]: `def _render_page_image(pdf_path: Path, page_number: int, output_dir: Path) -> Path`
- **function `_run_tesseract_tsv`** [L72-79]: `def _run_tesseract_tsv(tesseract_path, image_path, tess_language, tessdata_dir, timeout)`
- **function `_parse_tsv`** [L82-129]: `def _parse_tsv(tsv_text: str) -> List[dict]` - Deterministically parse Tesseract TSV word-level rows. Raises ValueError on malformed input.
- **function `_reconstruct_text_and_spans`** [L132-172]: `def _reconstruct_text_and_spans(words, pdf_width, pdf_height, image_width, image_height)` - Group words into lines by block/par/line IDs; join words with a space and
- **function `_error_page_result`** [L175-192]: `def _error_page_result(page, image_path, image_hash, image_width, image_height, warnings, forced, code, message)`
- **function `_ocr_page`** [L195-279]: `def _ocr_page(pdf_path, page, tess_language, tesseract_path, tessdata_dir, timeout, output_dir, forced_page_review)`

