# `tests/core/test_data_spine.py`

- Source: [tests/core/test_data_spine.py](../../../../../tests/core/test_data_spine.py)
- Kind: python
- Lines: 40

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 6, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 1)
- `hashlib` (lines 2)
- `json` (lines 3)
- `unittest` (lines 4)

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

- **function `_document`** [L9-19]: `def _document()`
- **class `DataSpineTests(unittest.TestCase)`** [L22-40]
- **test `DataSpineTests.test_json_round_trip_keeps_source_and_metadata`** [L23-25]: `def test_json_round_trip_keeps_source_and_metadata(self)`
- **test `DataSpineTests.test_legacy_reading_never_invents_input_hash`** [L27-40]: `def test_legacy_reading_never_invents_input_hash(self)`

