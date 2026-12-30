# `scholarly_translation/sources/scanned_ocr.py`

- Source: [scholarly_translation/sources/scanned_ocr.py](../../../../../scholarly_translation/sources/scanned_ocr.py)
- Kind: python
- Lines: 257

## Module docstring

> SCANNED-OCR (audit/contracts/scanned_ocr_vision.md): scanned PDF pages in the
> simple translation flow.

## Imports

### Internal (repo files)

- `from . import ocr` -> [scholarly_translation/sources/ocr.py](ocr.py.md) (line 26, via relative)
- `from ..models.adapter import IMAGE_TOKEN_ALLOWANCE, ImagePrompt` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 27, via relative)
- `from ..core.source_reading import OCR_VISION_STAGE` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 28, via relative)

### External (third-party)

- `PIL` (lines 24)

### Standard library

- `__future__` (lines 12)
- `concurrent` (lines 14)
- `difflib` (lines 15)
- `hashlib` (lines 16)
- `io` (lines 17)
- `json` (lines 18)
- `os` (lines 19)
- `pathlib` (lines 22)
- `re` (lines 20)
- `shutil` (lines 21)
- `urllib` (lines 155)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 41, import)
- [tests/ocr_fixture.py](../../tests/ocr_fixture.py.md) (line 20, import)
- [tests/sources/test_bundled_tesseract.py](../../tests/sources/test_bundled_tesseract.py.md) (line 11, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 7, import)
- [tests/sources/test_ocr.py](../../tests/sources/test_ocr.py.md) (line 10, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 21, import)

## Top-level constants

- `BUNDLED_TESSDATA`
- `BUNDLED_TESSERACT`
- `DISAGREEMENT_RATIO`
- `OCR_PAGE_TIMEOUT_SECONDS`
- `PROMPT_PATH`
- `VISION_IMAGE_LONG_EDGE`
- `VISION_STAGE`
- `_FENCE_RE`
- `_HEBREW_RE`
- `_LANGUAGE_NAMES`

## Classes and functions

- **class `ScannedOcrError(Exception)`** [L44-45] - Clear, user-facing reason why scanned pages cannot be recognised.
- **function `find_tesseract`** [L48-61]: `def find_tesseract()` - Path of a usable Tesseract executable, or None.
- **function `tessdata_for`** [L64-75]: `def tessdata_for(language, tesseract_path)` - None to use the system models, else the bundled tessdata folder; raises when
- **function `ocr_ready`** [L78-87]: `def ocr_ready(language)` - (ok, reason) for the preview and settings: can scanned pages be read here?
- **function `scanned_pages`** [L90-92]: `def scanned_pages(document)` - PDF pages that have no usable digital text.
- **function `run_local_ocr`** [L95-151]: `def run_local_ocr(pdf_path, document, folder, progress=None)` - Tesseract every scanned page (cached per page) and return a ``local-ocr@1`` bundle.
- **function `_uri_path`** [L154-158]: `def _uri_path(uri)`
- **function `page_image_for_model`** [L161-171]: `def page_image_for_model(entry)` - Deterministic JPEG of the page (long edge <= VISION_IMAGE_LONG_EDGE).
- **function `vision_prompt`** [L174-178]: `def vision_prompt(entry, language)`
- **function `vision_output_cap`** [L181-184]: `def vision_output_cap(entry, max_output_tokens)` - Generous output bound: the page text plus room for repairs and formulas.
- **function `parse_vision_text`** [L187-197]: `def parse_vision_text(raw_text)` - Validator for the reviewer's answer: non-empty source-language page text.
- **function `merge_reviewed_entry`** [L200-228]: `def merge_reviewed_entry(entry, reviewed_text)` - OCR page entry carrying the reviewed text. Words that match the Tesseract
- **function `review_with_vision`** [L231-245]: `def review_with_vision(bundle, language, run_call, vision_model, progress=None)` - Vision-review every readable OCR page via ``run_call(entry, prompt)`` (which
- **function `ocr_summary`** [L248-257]: `def ocr_summary(bundle)` - Small per-job report: pages, errors, low agreement pages.

