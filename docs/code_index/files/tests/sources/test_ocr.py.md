# `tests/sources/test_ocr.py`

- Source: [tests/sources/test_ocr.py](../../../../../tests/sources/test_ocr.py)
- Kind: python
- Lines: 291

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import __main__` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 8, via unique basename)
- `from scholarly_translation.sources.ocr import OCRInputError, _parse_tsv, _reconstruct_text_and_spans, run_ocr` -> [scholarly_translation/sources/ocr.py](../../scholarly_translation/sources/ocr.py.md) (line 9, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.store import save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 16, via unique basename)
- `from ocr_fixture import SENTINEL_WORD, build_digital_plus_image_fixture, build_image_only_fixture, build_multi_page_mixed_fixture, write_fake_tesseract` -> [tests/ocr_fixture.py](../ocr_fixture.py.md) (line 18, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 1)
- `pathlib` (lines 6)
- `subprocess` (lines 4)
- `tempfile` (lines 2)
- `unittest` (lines 3, 5)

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

- `REAL_TESSERACT_PATH`
- `VALID_TSV`

## Classes and functions

- **class `ParseTsvTests(unittest.TestCase)`** [L35-61]
- **test `ParseTsvTests.test_nonfinite_negative_and_outside_image_coordinates`** [L36-41]: `def test_nonfinite_negative_and_outside_image_coordinates(self)`
- **test `ParseTsvTests.test_parses_word_level_rows_only`** [L42-44]: `def test_parses_word_level_rows_only(self)`
- **test `ParseTsvTests.test_rejects_out_of_range_confidence`** [L46-49]: `def test_rejects_out_of_range_confidence(self)`
- **test `ParseTsvTests.test_rejects_malformed_header`** [L51-53]: `def test_rejects_malformed_header(self)`
- **test `ParseTsvTests.test_rejects_malformed_row`** [L55-57]: `def test_rejects_malformed_row(self)`
- **test `ParseTsvTests.test_empty_output_raises`** [L59-61]: `def test_empty_output_raises(self)`
- **class `ReconstructionTests(unittest.TestCase)`** [L64-75]
- **test `ReconstructionTests.test_line_breaks_from_block_par_line_ids_and_exact_offsets`** [L65-75]: `def test_line_breaks_from_block_par_line_ids_and_exact_offsets(self)`
- **class `SelectionAndInputErrorTests(unittest.TestCase)`** [L78-145]
- **method `SelectionAndInputErrorTests._document_and_pdf`** [L79-83]: `def _document_and_pdf(self, tmp_path: Path)`
- **test `SelectionAndInputErrorTests.test_unsupported_language_raises_before_work`** [L85-91]: `def test_unsupported_language_raises_before_work(self)`
- **test `SelectionAndInputErrorTests.test_invalid_timeout_raises_before_work`** [L93-100]: `def test_invalid_timeout_raises_before_work(self)`
- **test `SelectionAndInputErrorTests.test_hash_mismatch_raises`** [L102-110]: `def test_hash_mismatch_raises(self)`
- **test `SelectionAndInputErrorTests.test_invalid_page_selection_raises`** [L112-121]: `def test_invalid_page_selection_raises(self)`
- **test `SelectionAndInputErrorTests.test_default_selection_skips_digital_page_ocrs_image_page`** [L123-133]: `def test_default_selection_skips_digital_page_ocrs_image_page(self)`
- **test `SelectionAndInputErrorTests.test_explicit_selection_flags_forced_page_review`** [L135-145]: `def test_explicit_selection_flags_forced_page_review(self)`
- **class `FakeEngineOutcomeTests(unittest.TestCase)`** [L148-225]
- **method `FakeEngineOutcomeTests._single_image_document`** [L149-153]: `def _single_image_document(self, tmp_path: Path)`
- **test `FakeEngineOutcomeTests.test_success_produces_words_and_needs_human_status`** [L155-169]: `def test_success_produces_words_and_needs_human_status(self)`
- **test `FakeEngineOutcomeTests.test_low_confidence_flagged`** [L171-178]: `def test_low_confidence_flagged(self)`
- **test `FakeEngineOutcomeTests.test_failure_needs_human_without_private_stderr_leak`** [L180-193]: `def test_failure_needs_human_without_private_stderr_leak(self)`
- **test `FakeEngineOutcomeTests.test_timeout_needs_human`** [L195-205]: `def test_timeout_needs_human(self)`
- **test `FakeEngineOutcomeTests.test_malformed_output_needs_human`** [L207-215]: `def test_malformed_output_needs_human(self)`
- **test `FakeEngineOutcomeTests.test_engine_unavailable_needs_human`** [L217-225]: `def test_engine_unavailable_needs_human(self)`
- **class `CliTests(unittest.TestCase)`** [L228-251]
- **test `CliTests.test_cli_ocr_pdf_writes_bundle_and_image`** [L229-251]: `def test_cli_ocr_pdf_writes_bundle_and_image(self)`
- **class `RealEngineTests(unittest.TestCase)`** [L255-287] decorators: @unittest.skipUnless(Path(REAL_TESSERACT_PATH).is_file(), 'local Tesseract engine not installed')
- **test `RealEngineTests.test_standalone_language_directory_produces_tsv_and_provenance`** [L257-271]: `def test_standalone_language_directory_produces_tsv_and_provenance(self)` decorators: @unittest.skipUnless(Path('cache/ocr/tessdata/eng.traineddata').is_file(), 'optional best weights not installed')
- **test `RealEngineTests.test_clear_page_recognized_blurred_page_stays_needs_human`** [L273-287]: `def test_clear_page_recognized_blurred_page_stays_needs_human(self)`

