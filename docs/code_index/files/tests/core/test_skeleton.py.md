# `tests/core/test_skeleton.py`

- Source: [tests/core/test_skeleton.py](../../../../../tests/core/test_skeleton.py)
- Kind: python
- Lines: 151

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 3, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 9, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 1)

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

- **class `RecordValidationTests(unittest.TestCase)`** [L12-134]
- **test `RecordValidationTests.test_segment_rejects_empty_id`** [L13-22]: `def test_segment_rejects_empty_id(self)`
- **test `RecordValidationTests.test_segment_rejects_negative_span`** [L24-33]: `def test_segment_rejects_negative_span(self)`
- **test `RecordValidationTests.test_page_rejects_mismatched_parent`** [L35-45]: `def test_page_rejects_mismatched_parent(self)`
- **test `RecordValidationTests.test_document_rejects_nonpositive_version`** [L47-57]: `def test_document_rejects_nonpositive_version(self)`
- **test `RecordValidationTests.test_document_rejects_unsupported_schema_version`** [L59-69]: `def test_document_rejects_unsupported_schema_version(self)`
- **test `RecordValidationTests.test_document_rejects_bool_schema_version`** [L71-83]: `def test_document_rejects_bool_schema_version(self)`
- **test `RecordValidationTests.test_segment_rejects_span_length_mismatch`** [L85-94]: `def test_segment_rejects_span_length_mismatch(self)`
- **test `RecordValidationTests.test_document_from_dict_rejects_none_page`** [L96-108]: `def test_document_from_dict_rejects_none_page(self)`
- **test `RecordValidationTests.test_page_rejects_duplicate_segment_ids`** [L110-120]: `def test_page_rejects_duplicate_segment_ids(self)`
- **test `RecordValidationTests.test_document_rejects_duplicate_page_numbers`** [L122-134]: `def test_document_rejects_duplicate_page_numbers(self)`
- **class `DeterministicIdTests(unittest.TestCase)`** [L137-147]
- **test `DeterministicIdTests.test_same_inputs_same_id`** [L138-139]: `def test_same_inputs_same_id(self)`
- **test `DeterministicIdTests.test_different_inputs_different_id`** [L141-142]: `def test_different_inputs_different_id(self)`
- **test `DeterministicIdTests.test_no_boundary_ambiguity_across_parts`** [L144-147]: `def test_no_boundary_ambiguity_across_parts(self)`

