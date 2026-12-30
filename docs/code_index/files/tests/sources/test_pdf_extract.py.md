# `tests/sources/test_pdf_extract.py`

- Source: [tests/sources/test_pdf_extract.py](../../../../../tests/sources/test_pdf_extract.py)
- Kind: python
- Lines: 333

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.sources.pdf_extract import ExtractionError, _line_box, extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 7, via unique basename)
- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 12, via unique basename)
- `from pdf_fixture import PAGE1_LINES, PAGE2_LINES, build_blank_page_fixture, build_two_page_fixture` -> [tests/pdf_fixture.py](../pdf_fixture.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate.document_draft import structure_from_document` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 68, via unique basename) (inside a function)
- `from scholarly_translation.sources import pdf_extract` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 81, via unique basename) (inside a function)

### External (third-party)

- `pdfplumber` (lines 80)
- `reportlab` (lines 19, 109, 110)

### Standard library

- `copy` (lines 94)
- `hashlib` (lines 207)
- `json` (lines 1)
- `pathlib` (lines 4)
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

- none

## Classes and functions

- **function `_draw`** [L17-26]: `def _draw(path, rows, rules=())` - One LETTER page: ``rows`` of (x, y from the top, text), ``rules`` of y from the top.
- **class `TwoColumnPageTests(unittest.TestCase)`** [L29-75]
- **method `TwoColumnPageTests._texts`** [L34-38]: `def _texts(self, rows, rules=())`
- **test `TwoColumnPageTests.test_columns_are_read_one_after_the_other`** [L40-45]: `def test_columns_are_read_one_after_the_other(self)`
- **test `TwoColumnPageTests.test_other_pages_stay_as_extracted`** [L47-65]: `def test_other_pages_stay_as_extracted(self)`
- **test `TwoColumnPageTests.test_the_second_column_keeps_its_own_paragraphs`** [L67-75]: `def test_the_second_column_keeps_its_own_paragraphs(self)`
- **class `ExtractPdfTests(unittest.TestCase)`** [L78-329]
- **test `ExtractPdfTests.test_each_page_is_released_before_the_next_is_read`** [L79-88]: `def test_each_page_is_released_before_the_next_is_read(self)`
- **test `ExtractPdfTests.test_schema_3_pdf_requires_geometry_and_source_text`** [L90-101]: `def test_schema_3_pdf_requires_geometry_and_source_text(self)`
- **test `ExtractPdfTests.test_nonpositive_and_nonfinite_geometry_rejected`** [L103-106]: `def test_nonpositive_and_nonfinite_geometry_rejected(self)`
- **test `ExtractPdfTests.test_encrypted_pdf_fails_without_password_disclosure`** [L108-118]: `def test_encrypted_pdf_fails_without_password_disclosure(self)`
- **method `ExtractPdfTests._fixture`** [L120-123]: `def _fixture(self, tmp_dir: Path) -> Path`
- **test `ExtractPdfTests.test_extract_two_pages_reading_order_and_content`** [L125-155]: `def test_extract_two_pages_reading_order_and_content(self)`
- **test `ExtractPdfTests.test_spans_and_bboxes`** [L157-174]: `def test_spans_and_bboxes(self)`
- **test `ExtractPdfTests.test_stable_ids_on_repeat_and_relocation`** [L176-191]: `def test_stable_ids_on_repeat_and_relocation(self)`
- **test `ExtractPdfTests.test_ids_change_with_bytes_or_version`** [L193-204]: `def test_ids_change_with_bytes_or_version(self)`
- **test `ExtractPdfTests.test_measured_hash_matches_file`** [L206-213]: `def test_measured_hash_matches_file(self)`
- **test `ExtractPdfTests.test_blank_page_flagged_needs_ocr`** [L215-224]: `def test_blank_page_flagged_needs_ocr(self)`
- **test `ExtractPdfTests.test_persist_and_reload_roundtrip`** [L226-234]: `def test_persist_and_reload_roundtrip(self)`
- **test `ExtractPdfTests.test_legacy_schema_1_and_2_still_readable`** [L236-264]: `def test_legacy_schema_1_and_2_still_readable(self)`
- **test `ExtractPdfTests.test_missing_pdf_raises_extraction_error`** [L266-268]: `def test_missing_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_empty_file_raises_extraction_error`** [L270-275]: `def test_empty_file_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_corrupt_pdf_raises_extraction_error`** [L277-282]: `def test_corrupt_pdf_raises_extraction_error(self)`
- **test `ExtractPdfTests.test_invalid_bbox_raises_record_validation_error`** [L284-294]: `def test_invalid_bbox_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_bbox_out_of_page_bounds_raises_record_validation_error`** [L296-315]: `def test_bbox_out_of_page_bounds_raises_record_validation_error(self)`
- **test `ExtractPdfTests.test_degenerate_line_boxes_become_valid_page_evidence`** [L317-329]: `def test_degenerate_line_boxes_become_valid_page_evidence(self)`

