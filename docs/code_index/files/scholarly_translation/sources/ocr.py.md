# `scholarly_translation/sources/ocr.py`

- Source: [scholarly_translation/sources/ocr.py](../../../../../scholarly_translation/sources/ocr.py)
- Kind: python
- Lines: 404

## Module docstring

> Local Tesseract OCR fallback for image-only or failed-text pages.

## Imports

### Internal (repo files)

- `from ..core.records import Document` -> [scholarly_translation/core/records.py](../core/records.py.md) (line 22, via relative)

### External (third-party)

- `PIL` (lines 20)
- `pdfplumber` (lines 19)

### Standard library

- `__future__` (lines 6)
- `contextlib` (lines 8)
- `hashlib` (lines 9)
- `json` (lines 10)
- `math` (lines 11)
- `pathlib` (lines 16)
- `re` (lines 12)
- `statistics` (lines 13)
- `subprocess` (lines 14)
- `tempfile` (lines 15)
- `typing` (lines 17)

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
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 11, import)

## Top-level constants

- `DROP_CAP_SIZE`
- `LANGUAGE_MAP`
- `LOW_CONFIDENCE_THRESHOLD`
- `RENDER_DPI`
- `SCHEMA_VERSION`
- `STAGE_ID`
- `STAGE_VERSION`
- `_AFTER_A`
- `_TSV_HEADER`

## Classes and functions

- **function `_canonical_document_hash`** [L39-43]: `def _canonical_document_hash(document: Document) -> str`
- **function `_engine_version`** [L46-54]: `def _engine_version(tesseract_path: str, timeout: float) -> str`
- **function `_model_file_hash`** [L57-66]: `def _model_file_hash(tessdata_dir: Optional[str], tess_language: str) -> Optional[str]`
- **function `_render_page_image`** [L69-74]: `def _render_page_image(pdf_path: Path, page_number: int, output_dir: Path) -> Path`
- **function `_run_tesseract_tsv`** [L77-84]: `def _run_tesseract_tsv(tesseract_path, image_path, tess_language, tessdata_dir, timeout, *options)`
- **function `_parse_tsv`** [L87-134]: `def _parse_tsv(tsv_text: str) -> List[dict]` - Deterministically parse Tesseract TSV word-level rows. Raises ValueError on malformed input.
- **function `_line_key`** [L137-138]: `def _line_key(word)`
- **function `_find_drop_caps`** [L141-180]: `def _find_drop_caps(words, image)` - ``(boxes, line height)`` of the enlarged letters that open a paragraph. The engine leaves such
- **function `_read_drop_caps`** [L183-231]: `def _read_drop_caps(words, image_path, read)` - ``words`` with each enlarged first letter joined to the word it opens. The letter is read by
- **function `_stands_alone`** [L239-248]: `def _stands_alone(letter, rest, words)` - Whether the letter is a word ("A man") and not the start of one ("A|lthough"). The page tells
- **function `_reconstruct_text_and_spans`** [L251-291]: `def _reconstruct_text_and_spans(words, pdf_width, pdf_height, image_width, image_height)` - Group words into lines by block/par/line IDs; join words with a space and
- **function `_error_page_result`** [L294-311]: `def _error_page_result(page, image_path, image_hash, image_width, image_height, warnings, forced, code, message)`
- **function `_ocr_page`** [L314-404]: `def _ocr_page(pdf_path, page, tess_language, tesseract_path, tessdata_dir, timeout, output_dir, forced_page_review)`

