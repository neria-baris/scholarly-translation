# `tests/sources/test_ocr.py`

- Source: [tests/sources/test_ocr.py](../../../../../tests/sources/test_ocr.py)
- Kind: python
- Lines: 263

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources import scanned_ocr` -> [scholarly_translation/sources/scanned_ocr.py](../../scholarly_translation/sources/scanned_ocr.py.md) (line 10, via unique basename)
- `from scholarly_translation.sources.ocr import _ocr_page, _parse_tsv, _read_drop_caps, _reconstruct_text_and_spans, _stands_alone` -> [scholarly_translation/sources/ocr.py](../../scholarly_translation/sources/ocr.py.md) (line 11, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 13, via unique basename)
- `from scholarly_translation.sources.scanned_ocr import ScannedOcrError` -> [scholarly_translation/sources/scanned_ocr.py](../../scholarly_translation/sources/scanned_ocr.py.md) (line 14, via unique basename)
- `from ocr_fixture import SENTINEL_WORD, build_digital_plus_image_fixture, build_image_only_fixture, build_multi_page_mixed_fixture, run_ocr_with, write_fake_tesseract` -> [tests/ocr_fixture.py](../ocr_fixture.py.md) (line 16, via unique basename)

### External (third-party)

- `PIL` (lines 8)

### Standard library

- `pathlib` (lines 6)
- `subprocess` (lines 3)
- `tempfile` (lines 1)
- `types` (lines 4)
- `unittest` (lines 2, 5)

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

- `FONT`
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
- **class `SelectionTests(unittest.TestCase)`** [L78-102]
- **test `SelectionTests.test_unsupported_language_raises_before_work`** [L79-87]: `def test_unsupported_language_raises_before_work(self)`
- **test `SelectionTests.test_digital_page_is_skipped_and_image_page_is_read`** [L89-102]: `def test_digital_page_is_skipped_and_image_page_is_read(self)`
- **class `FakeEngineOutcomeTests(unittest.TestCase)`** [L105-175]
- **method `FakeEngineOutcomeTests._single_image_document`** [L106-110]: `def _single_image_document(self, tmp_path: Path)`
- **test `FakeEngineOutcomeTests.test_success_produces_words_and_needs_human_status`** [L112-125]: `def test_success_produces_words_and_needs_human_status(self)`
- **test `FakeEngineOutcomeTests.test_low_confidence_flagged`** [L127-133]: `def test_low_confidence_flagged(self)`
- **test `FakeEngineOutcomeTests.test_failure_needs_human_without_private_stderr_leak`** [L135-147]: `def test_failure_needs_human_without_private_stderr_leak(self)`
- **test `FakeEngineOutcomeTests.test_timeout_needs_human`** [L149-158]: `def test_timeout_needs_human(self)`
- **test `FakeEngineOutcomeTests.test_malformed_output_needs_human`** [L160-167]: `def test_malformed_output_needs_human(self)`
- **test `FakeEngineOutcomeTests.test_engine_unavailable_needs_human`** [L169-175]: `def test_engine_unavailable_needs_human(self)`
- **class `DropCapTests(unittest.TestCase)`** [L179-224] decorators: @unittest.skipUnless(scanned_ocr.find_tesseract(), 'no Tesseract engine') - A page whose first paragraph opens with an enlarged letter, read by the real engine.
- **method `DropCapTests.read`** [L184-202]: `def read(self, letter, first, framed=False)`
- **test `DropCapTests.test_the_letter_joins_its_word`** [L204-206]: `def test_the_letter_joins_its_word(self)`
- **test `DropCapTests.test_a_letter_that_is_a_word_keeps_its_space`** [L208-212]: `def test_a_letter_that_is_a_word_keeps_its_space(self)`
- **test `DropCapTests.test_a_letter_without_a_place_changes_nothing`** [L214-221]: `def test_a_letter_without_a_place_changes_nothing(self)`
- **test `DropCapTests.test_no_letter_is_made_of_a_frame`** [L223-224]: `def test_no_letter_is_made_of_a_frame(self)`
- **class `RealEngineTests(unittest.TestCase)`** [L228-259] decorators: @unittest.skipUnless(Path(REAL_TESSERACT_PATH).is_file(), 'local Tesseract engine not installed')
- **test `RealEngineTests.test_standalone_language_directory_produces_tsv_and_provenance`** [L230-244]: `def test_standalone_language_directory_produces_tsv_and_provenance(self)` decorators: @unittest.skipUnless(Path('cache/ocr/tessdata/eng.traineddata').is_file(), 'optional best weights not installed')
- **test `RealEngineTests.test_clear_page_recognized_blurred_page_stays_needs_human`** [L246-259]: `def test_clear_page_recognized_blurred_page_stays_needs_human(self)`

