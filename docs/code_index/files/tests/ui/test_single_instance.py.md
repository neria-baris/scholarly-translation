# `tests/ui/test_single_instance.py`

- Source: [tests/ui/test_single_instance.py](../../../../../tests/ui/test_single_instance.py)
- Kind: python
- Lines: 43

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 7, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 8, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 5)
- `subprocess` (lines 1)
- `sys` (lines 2)
- `tempfile` (lines 3)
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

- `CLAIM`
- `ROOT`

## Classes and functions

- **class `SingleInstanceTests(unittest.TestCase)`** [L15-39]
- **method `SingleInstanceTests.claim_elsewhere`** [L16-19]: `def claim_elsewhere(self, folder)`
- **test `SingleInstanceTests.test_second_server_on_the_same_folder_is_refused`** [L21-30]: `def test_second_server_on_the_same_folder_is_refused(self)`
- **test `SingleInstanceTests.test_running_url_accepts_only_a_local_ui_address`** [L32-39]: `def test_running_url_accepts_only_a_local_ui_address(self)`

