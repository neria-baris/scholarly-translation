# `tests/ui/test_ui_status.py`

- Source: [tests/ui/test_ui_status.py](../../../../../tests/ui/test_ui_status.py)
- Kind: python
- Lines: 102

## Module docstring

> Static and node checks for UI-STATUS: short result card and clear processing rows.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `json` (lines 2)
- `pathlib` (lines 7)
- `re` (lines 3)
- `shutil` (lines 4)
- `subprocess` (lines 5)
- `unittest` (lines 6)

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

- `UI_DIR`

## Classes and functions

- **function `_read`** [L12-13]: `def _read(name)`
- **function `_function`** [L16-23]: `def _function(js, name)`
- **class `ResultCardTests(unittest.TestCase)`** [L26-56]
- **method `ResultCardTests.setUp`** [L27-28]: `def setUp(self)`
- **test `ResultCardTests.test_limitations_grouped_not_joined`** [L30-35]: `def test_limitations_grouped_not_joined(self)`
- **test `ResultCardTests.test_single_collapsed_details_holds_secondary_ids`** [L37-45]: `def test_single_collapsed_details_holds_secondary_ids(self)`
- **test `ResultCardTests.test_review_notes_truncated_and_not_in_notice`** [L47-50]: `def test_review_notes_truncated_and_not_in_notice(self)`
- **test `ResultCardTests.test_notice_keeps_error_and_demo`** [L52-56]: `def test_notice_keeps_error_and_demo(self)`
- **class `ProcessingRowsTests(unittest.TestCase)`** [L59-98]
- **method `ProcessingRowsTests.setUp`** [L60-61]: `def setUp(self)`
- **test `ProcessingRowsTests.test_usage_isolated_ltr_with_separators`** [L63-71]: `def test_usage_isolated_ltr_with_separators(self)`
- **test `ProcessingRowsTests.test_labelled_rows`** [L73-78]: `def test_labelled_rows(self)`
- **test `ProcessingRowsTests.test_node_helpers`** [L81-98]: `def test_node_helpers(self)` decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')

