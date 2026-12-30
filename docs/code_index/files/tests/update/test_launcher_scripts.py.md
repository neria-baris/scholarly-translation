# `tests/update/test_launcher_scripts.py`

- Source: [tests/update/test_launcher_scripts.py](../../../../../tests/update/test_launcher_scripts.py)
- Kind: python
- Lines: 105

## Module docstring

> Static checks of the C6 steps in run-ui.ps1 / install.ps1 / Install.bat.

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 7, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 5)
- `re` (lines 3)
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

- `ROOT`

## Classes and functions

- **function `read`** [L12-13]: `def read(name)`
- **class `RunUiUpdateTests(unittest.TestCase)`** [L16-66]
- **method `RunUiUpdateTests.setUp`** [L17-18]: `def setUp(self)`
- **test `RunUiUpdateTests.test_installed_mode_needs_marker_and_current_pointer`** [L20-23]: `def test_installed_mode_needs_marker_and_current_pointer(self)`
- **test `RunUiUpdateTests.test_dev_checkout_launch_unchanged`** [L25-27]: `def test_dev_checkout_launch_unchanged(self)`
- **test `RunUiUpdateTests.test_staged_update_flow_order`** [L29-39]: `def test_staged_update_flow_order(self)`
- **test `RunUiUpdateTests.test_heartbeat_rollback`** [L41-45]: `def test_heartbeat_rollback(self)`
- **test `RunUiUpdateTests.test_rollback_runs_previous_versions_code`** [L47-52]: `def test_rollback_runs_previous_versions_code(self)`
- **test `RunUiUpdateTests.test_cli_module_exists_and_is_named`** [L54-56]: `def test_cli_module_exists_and_is_named(self)`
- **test `RunUiUpdateTests.test_cryptography_in_verify_list_and_requirements`** [L58-60]: `def test_cryptography_in_verify_list_and_requirements(self)`
- **test `RunUiUpdateTests.test_pip_only_into_project_environment`** [L62-63]: `def test_pip_only_into_project_environment(self)`
- **test `RunUiUpdateTests.test_ascii`** [L65-66]: `def test_ascii(self)`
- **class `InstallUpdateTests(unittest.TestCase)`** [L69-101]
- **method `InstallUpdateTests.setUp`** [L70-71]: `def setUp(self)`
- **test `InstallUpdateTests.test_zip_layout_steps`** [L73-78]: `def test_zip_layout_steps(self)`
- **test `InstallUpdateTests.test_current_pointer_written_last_and_atomically`** [L80-84]: `def test_current_pointer_written_last_and_atomically(self)`
- **test `InstallUpdateTests.test_dev_checkout_path_preserved`** [L86-89]: `def test_dev_checkout_path_preserved(self)`
- **test `InstallUpdateTests.test_version_validated`** [L91-92]: `def test_version_validated(self)`
- **test `InstallUpdateTests.test_cryptography_verified`** [L94-95]: `def test_cryptography_verified(self)`
- **test `InstallUpdateTests.test_install_bat_mentions_zip`** [L97-101]: `def test_install_bat_mentions_zip(self)`

