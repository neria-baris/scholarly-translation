# `tests/sources/test_pdf_extract.py`

- Source: [tests/sources/test_pdf_extract.py](../../../../../tests/sources/test_pdf_extract.py)
- Kind: python
- Lines: 374

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import __main__` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 6, via unique basename)
- `from scholarly_translation.sources.pdf_extract import ExtractionError, _line_box, extract_pdf, render_pages, write_comparison_html` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 7, via unique basename)
- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.store import load_document, save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 15, via unique basename)
- `from pdf_fixture import PAGE1_LINES, PAGE2_LINES, build_blank_page_fixture, build_two_page_fixture` -> [tests/pdf_fixture.py](../pdf_fixture.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate.document_draft import structure_from_document` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 71, via unique basename) (inside a function)
- `from scholarly_translation.sources import pdf_extract` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 84, via unique basename) (inside a function)

### External (third-party)

- `pdfplumber` (lines 83)
- `reportlab` (lines 22, 112, 113)

### Standard library

- `copy` (lines 97)
- `hashlib` (lines 210)
- `pathlib` (lines 3)
- `tempfile` (lines 1)
- `unittest` (lines 2, 4)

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

- **function `_draw`** [L20-29]: `def _draw(path, rows, rules=())` - One LETTER page: ``rows`` of (x, y from the top, text), ``rules`` of y from the top.
- **class `TwoColumnPageTests(unittest.TestCase)`** [L32-78]
- **method `TwoColumnPageTests._texts`** [L37-41]: `def _texts(self, rows, rules=())`
- **test `TwoColumnPageTests.test_columns_are_read_one_after_the_other`** [L43-48]: `def test_columns_are_read_one_after_the_other(self)`
- **test `TwoColumnPageTests.test_other_pages_stay_as_extracted`** [L50-68]: `def test_other_pages_stay_as_extracted(self)`
- **test `TwoColumnPageTests.test_the_second_column_keeps_its_own_paragraphs`** [L70-78]: `def test_the_second_column_keeps_its_own_paragraphs(self)`
- **class `ExtractPdfTests(unittest.TestCase)`** [L81-370]
- **test `ExtractPdfTests.test_each_page_is_released_before_the_next_is_read`** [L82-91]: `def test_each_page_is_released_before_the_next_is_read(self)`
- **test `ExtractPdfTests.test_schema_3_pdf_requires_geometry_and_source_text`** [L93-104]: `def test_schema_3_pdf_requires_geometry_and_source_text(self)`
- **test `ExtractPdfTests.test_nonpositive_and_nonfinite_geometry_rejected`** [L106-109]: `def test_nonpositive_and_nonfinite_geometry_rejected(self)`
- **test `ExtractPdfTests.test_encrypted_pdf_fails_without_password_disclosure`** [L111-121]: `def test_encrypted_pdf_fails_without_password_disclosure(self)`
- **method `ExtractPdfTests._fixture`** [L123-126]: `def _fixture(self, tmp_dir: Path) -> Path`
- **test `ExtractPdfTests.test_extract_two_pages_reading_order_and_content`** [L128-158]: `def test_extract_two_pages_reading_order_and_content(self)`
- **test `ExtractPdfTests.test_spans_and_bboxes`** [L160-177]: `def test_spans_and_bboxes(self)`
- **test `ExtractPdfTests.test_stable_ids_on_repeat_and_relocation`** [L179-194]: `def test_stable_ids_on_repeat_and_relocation(self)`
- **test `ExtractPdfTests.test_ids_change_with_bytes_or_version`** [L196-207]: `def test_ids_change_with_bytes_or_version(self)`
- **test `ExtractPdfTests.test_measured_hash_matches_file`** [L209-216]: `def test_measured_hash_matches_file(self)`
- **test `ExtractPdfTests.test_blank_page_flagged_needs_ocr`** [L218-227]: `def test_blank_page_flagged_needs_ocr(self)`
- **test `ExtractPdfTests.test_persist_and_reload_roundtrip`** [L229-239]: `def test_persist_and_reload_roundtrip(self)`
- **test `ExtractPdfTests.test_legacy_schema_1_and_2_still_readable`** [L241-269]: `def test_legacy_schema_1_and_2_still_readable(self)`
- **test `ExtractPdfTests.test_missing_pdf_raises_extraction_error`** [L271-273]: `def test_missing_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_empty_file_raises_extraction_error`** [L275-280]: `def test_empty_file_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_corrupt_pdf_raises_extraction_error`** [L282-287]: `def test_corrupt_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_invalid_bbox_raises_record_validation_error`** [L289-299]: `def test_invalid_bbox_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_bbox_out_of_page_bounds_raises_record_validation_error`** [L301-320]: `def test_bbox_out_of_page_bounds_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_degenerate_line_boxes_become_valid_page_evidence`** [L322-334]: `def test_degenerate_line_boxes_become_valid_page_evidence(self)`
- **test `ExtractPdfTests.test_render_pages_and_comparison_html`** [L336-353]: `def test_render_pages_and_comparison_html(self)`
- **test `ExtractPdfTests.test_cli_extract_pdf_writes_expected_outputs_and_inspect_consumes_it`** [L355-370]: `def test_cli_extract_pdf_writes_expected_outputs_and_inspect_consumes_it(self)`

