# `tests/sources/test_scanned_ocr.py`

- Source: [tests/sources/test_scanned_ocr.py](../../../../../tests/sources/test_scanned_ocr.py)
- Kind: python
- Lines: 262

## Module docstring

> SCANNED-OCR (audit/contracts/scanned_ocr_vision.md): scanned PDFs in the simple
> flow, local Tesseract plus a journaled vision review. Offline: fake model adapters;
> the end-to-end tests need a local Tesseract and are skipped without one.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import job_blocks` -> [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 19, via unique basename)
- `from scholarly_translation.sources import pdf_extract` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 20, via unique basename)
- `from scholarly_translation.sources import scanned_ocr` -> [scholarly_translation/sources/scanned_ocr.py](../../scholarly_translation/sources/scanned_ocr.py.md) (line 21, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentJobs` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 22, via unique basename)
- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter, ImagePrompt, OpenAICompatibleTextGenerationAdapter, OpenAITextGenerationAdapter, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 23, via unique basename)
- `from scholarly_translation.models.config import ProviderDefinition` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 27, via unique basename)
- `from scholarly_translation.core.source_reading import OCR_VISION_STAGE, build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 28, via unique basename)

### External (third-party)

- `PIL` (lines 15)
- `reportlab` (lines 16, 17)

### Standard library

- `io` (lines 4)
- `json` (lines 5)
- `pathlib` (lines 11)
- `re` (lines 6)
- `sqlite3` (lines 7)
- `tempfile` (lines 8)
- `time` (lines 9)
- `types` (lines 12)
- `unittest` (lines 10, 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `CONFIG`
- `LINES`
- `TESSERACT`

## Classes and functions

- **function `make_scanned_pdf`** [L40-59]: `def make_scanned_pdf(path, pages=1)`
- **function `result`** [L62-63]: `def result(text, model='fake-vision-1', status='completed')`
- **class `FakeModel`** [L66-92] - Vision review returns corrected page text; translation returns Hebrew.
- **method `FakeModel.__init__`** [L68-70]: `def __init__(self, vision_text='The theory of numbers is old.\n\nEvery even number greater than two is the sum of two primes ⟦p + q⟧.', fail_vision=False)`
- **method `FakeModel.generate`** [L72-92]: `def generate(self, prompt, model)`
- **class `UnitTests(unittest.TestCase)`** [L95-174]
- **method `UnitTests.entry`** [L96-107]: `def entry(self)`
- **test `UnitTests.test_alignment_keeps_matched_boxes_and_flags_changes`** [L109-120]: `def test_alignment_keeps_matched_boxes_and_flags_changes(self)`
- **test `UnitTests.test_a_failed_page_is_read_again_by_the_next_run`** [L122-137]: `def test_a_failed_page_is_read_again_by_the_next_run(self)`
- **test `UnitTests.test_vision_text_validator`** [L139-143]: `def test_vision_text_validator(self)`
- **test `UnitTests.test_adapters_send_the_image`** [L145-174]: `def test_adapters_send_the_image(self)`
- **class `ScannedFlowTests(unittest.TestCase)`** [L178-258] decorators: @unittest.skipUnless(TESSERACT, 'local Tesseract is not installed')
- **method `ScannedFlowTests.setUp`** [L179-184]: `def setUp(self)`
- **method `ScannedFlowTests.run_job`** [L186-191]: `def run_job(self, model, review='vision', jobs=None)`
- **method `ScannedFlowTests.wait`** [L193-201]: `def wait(self, jobs, job_id)`
- **test `ScannedFlowTests.test_local_ocr_bundle_is_valid_evidence`** [L203-209]: `def test_local_ocr_bundle_is_valid_evidence(self)`
- **test `ScannedFlowTests.test_scanned_book_translates_with_vision_review`** [L211-227]: `def test_scanned_book_translates_with_vision_review(self)`
- **test `ScannedFlowTests.test_review_off_uses_tesseract_text_without_vision_calls`** [L229-234]: `def test_review_off_uses_tesseract_text_without_vision_calls(self)`
- **test `ScannedFlowTests.test_failed_vision_offers_skip_and_resume_never_resends`** [L236-248]: `def test_failed_vision_offers_skip_and_resume_never_resends(self)`
- **test `ScannedFlowTests.test_scanned_preview_estimates_vision_review`** [L250-258]: `def test_scanned_preview_estimates_vision_review(self)`

