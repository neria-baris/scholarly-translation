# `tests/sources/test_pdf_extract.py`

- Source: [tests/sources/test_pdf_extract.py](../../../../../tests/sources/test_pdf_extract.py)
- Kind: python
- Lines: 301

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import __main__` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 5, via unique basename)
- `from scholarly_translation.sources.pdf_extract import ExtractionError, _line_box, extract_pdf, render_pages, write_comparison_html` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 6, via unique basename)
- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.store import load_document, save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 14, via unique basename)
- `from pdf_fixture import PAGE1_LINES, PAGE2_LINES, build_blank_page_fixture, build_two_page_fixture` -> [tests/pdf_fixture.py](../pdf_fixture.py.md) (line 16, via unique basename)

### External (third-party)

- `reportlab` (lines 39, 40)

### Standard library

- `copy` (lines 24)
- `hashlib` (lines 137)
- `pathlib` (lines 3)
- `tempfile` (lines 1)
- `unittest` (lines 2)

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

- none

## Classes and functions

- **class `ExtractPdfTests(unittest.TestCase)`** [L19-297]
- **test `ExtractPdfTests.test_schema_3_pdf_requires_geometry_and_source_text`** [L20-31]: `def test_schema_3_pdf_requires_geometry_and_source_text(self)`
- **test `ExtractPdfTests.test_nonpositive_and_nonfinite_geometry_rejected`** [L33-36]: `def test_nonpositive_and_nonfinite_geometry_rejected(self)`
- **test `ExtractPdfTests.test_encrypted_pdf_fails_without_password_disclosure`** [L38-48]: `def test_encrypted_pdf_fails_without_password_disclosure(self)`
- **method `ExtractPdfTests._fixture`** [L50-53]: `def _fixture(self, tmp_dir: Path) -> Path`
- **test `ExtractPdfTests.test_extract_two_pages_reading_order_and_content`** [L55-85]: `def test_extract_two_pages_reading_order_and_content(self)`
- **test `ExtractPdfTests.test_spans_and_bboxes`** [L87-104]: `def test_spans_and_bboxes(self)`
- **test `ExtractPdfTests.test_stable_ids_on_repeat_and_relocation`** [L106-121]: `def test_stable_ids_on_repeat_and_relocation(self)`
- **test `ExtractPdfTests.test_ids_change_with_bytes_or_version`** [L123-134]: `def test_ids_change_with_bytes_or_version(self)`
- **test `ExtractPdfTests.test_measured_hash_matches_file`** [L136-143]: `def test_measured_hash_matches_file(self)`
- **test `ExtractPdfTests.test_blank_page_flagged_needs_ocr`** [L145-154]: `def test_blank_page_flagged_needs_ocr(self)`
- **test `ExtractPdfTests.test_persist_and_reload_roundtrip`** [L156-166]: `def test_persist_and_reload_roundtrip(self)`
- **test `ExtractPdfTests.test_legacy_schema_1_and_2_still_readable`** [L168-196]: `def test_legacy_schema_1_and_2_still_readable(self)`
- **test `ExtractPdfTests.test_missing_pdf_raises_extraction_error`** [L198-200]: `def test_missing_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_empty_file_raises_extraction_error`** [L202-207]: `def test_empty_file_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_corrupt_pdf_raises_extraction_error`** [L209-214]: `def test_corrupt_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_invalid_bbox_raises_record_validation_error`** [L216-226]: `def test_invalid_bbox_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_bbox_out_of_page_bounds_raises_record_validation_error`** [L228-247]: `def test_bbox_out_of_page_bounds_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_degenerate_line_boxes_become_valid_page_evidence`** [L249-261]: `def test_degenerate_line_boxes_become_valid_page_evidence(self)`
- **test `ExtractPdfTests.test_render_pages_and_comparison_html`** [L263-280]: `def test_render_pages_and_comparison_html(self)`
- **test `ExtractPdfTests.test_cli_extract_pdf_writes_expected_outputs_and_inspect_consumes_it`** [L282-297]: `def test_cli_extract_pdf_writes_expected_outputs_and_inspect_consumes_it(self)`

