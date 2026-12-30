# `tests/core/test_data_spine.py`

- Source: [tests/core/test_data_spine.py](../../../../../tests/core/test_data_spine.py)
- Kind: python
- Lines: 61

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import cmd_demo` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.records import Document, RecordValidationError` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.store import load_document, save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 12, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 1)
- `hashlib` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 8)
- `subprocess` (lines 4)
- `sys` (lines 5)
- `tempfile` (lines 6)
- `unittest` (lines 7)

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

- **class `DataSpineTests(unittest.TestCase)`** [L15-61]
- **test `DataSpineTests.test_producer_consumer_source_and_metadata`** [L16-29]: `def test_producer_consumer_source_and_metadata(self)`
- **test `DataSpineTests.test_legacy_reading_never_invents_input_hash`** [L31-46]: `def test_legacy_reading_never_invents_input_hash(self)`
- **test `DataSpineTests.test_cli_errors_do_not_echo_provider_or_model_values`** [L48-61]: `def test_cli_errors_do_not_echo_provider_or_model_values(self)`

