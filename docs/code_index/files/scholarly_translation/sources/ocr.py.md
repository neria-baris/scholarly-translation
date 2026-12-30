# `scholarly_translation/sources/ocr.py`

- Source: [scholarly_translation/sources/ocr.py](../../../../../scholarly_translation/sources/ocr.py)
- Kind: python
- Lines: 388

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

- [scholarly_translation/__main__.py](../__main__.py.md) (line 212, import)
- [scholarly_translation/sources/scanned_ocr.py](scanned_ocr.py.md) (line 26, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 13, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 9, import)

## Top-level constants

- `LANGUAGE_MAP`
- `LOW_CONFIDENCE_THRESHOLD`
- `RENDER_DPI`
- `SCHEMA_VERSION`
- `STAGE_ID`
- `STAGE_VERSION`
- `_TSV_HEADER`

## Classes and functions

- **class `OCRInputError(Exception)`** [L34-35] - Raised for invalid input, detected before any OCR work is attempted.
- **function `_require_positive_number`** [L38-41]: `def _require_positive_number(value, name: str) -> float`
- **function `_tesseract_language`** [L44-49]: `def _tesseract_language(language: str) -> str`
- **function `_select_pages`** [L52-70]: `def _select_pages(document: Document, requested_pages: Optional[List[int]])` - Return (selected pages in document order, set of page numbers forced by explicit selection).
- **function `_canonical_document_hash`** [L73-77]: `def _canonical_document_hash(document: Document) -> str`
- **function `_engine_version`** [L80-88]: `def _engine_version(tesseract_path: str, timeout: float) -> str`
- **function `_model_file_hash`** [L91-100]: `def _model_file_hash(tessdata_dir: Optional[str], tess_language: str) -> Optional[str]`
- **function `_render_page_image`** [L103-108]: `def _render_page_image(pdf_path: Path, page_number: int, output_dir: Path) -> Path`
- **function `_run_tesseract_tsv`** [L111-118]: `def _run_tesseract_tsv(tesseract_path, image_path, tess_language, tessdata_dir, timeout)`
- **function `_parse_tsv`** [L121-168]: `def _parse_tsv(tsv_text: str) -> List[dict]` - Deterministically parse Tesseract TSV word-level rows. Raises ValueError on malformed input.
- **function `_reconstruct_text_and_spans`** [L171-211]: `def _reconstruct_text_and_spans(words, pdf_width, pdf_height, image_width, image_height)` - Group words into lines by block/par/line IDs; join words with a space and
- **function `_error_page_result`** [L214-231]: `def _error_page_result(page, image_path, image_hash, image_width, image_height, warnings, forced, code, message)`
- **function `_ocr_page`** [L234-318]: `def _ocr_page(pdf_path, page, tess_language, tesseract_path, tessdata_dir, timeout, output_dir, forced_page_review)`
- **function `run_ocr`** [L321-388]: `def run_ocr(pdf_path, document: Document, language: str, tesseract_path: str, output_dir, tessdata_dir: Optional[str] = None, timeout: float = 30.0, pages: Optional[List[int]] = None) -> dict` - Run local OCR on selected pages of a validated schema-3 Document. Never mutates document.

