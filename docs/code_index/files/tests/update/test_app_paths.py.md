# `tests/update/test_app_paths.py`

- Source: [tests/update/test_app_paths.py](../../../../../tests/update/test_app_paths.py)
- Kind: python
- Lines: 103

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 5, via unique basename)

### External (third-party)

- none

### Standard library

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

- **class `DataRootTests(unittest.TestCase)`** [L8-51]
- **method `DataRootTests.setUp`** [L9-12]: `def setUp(self)`
- **method `DataRootTests.installed`** [L14-19]: `def installed(self, version='1.0.0')`
- **test `DataRootTests.test_dev_checkout_keeps_repo_outputs`** [L21-26]: `def test_dev_checkout_keeps_repo_outputs(self)`
- **test `DataRootTests.test_installed_uses_data_folder_and_version_from_folder`** [L28-32]: `def test_installed_uses_data_folder_and_version_from_folder(self)`
- **test `DataRootTests.test_app_folder_without_marker_is_not_an_install`** [L34-37]: `def test_app_folder_without_marker_is_not_an_install(self)`
- **test `DataRootTests.test_env_override_wins`** [L39-42]: `def test_env_override_wins(self)`
- **test `DataRootTests.test_default_install_root_under_localappdata`** [L44-45]: `def test_default_install_root_under_localappdata(self)`
- **test `DataRootTests.test_heartbeat_written_next_to_marker`** [L47-51]: `def test_heartbeat_written_next_to_marker(self)`
- **class `MigrationTests(DataRootTests)`** [L54-99]
- **test `MigrationTests.test_copies_once_never_deletes_and_is_idempotent`** [L55-73]: `def test_copies_once_never_deletes_and_is_idempotent(self)`
- **test `MigrationTests.test_existing_data_files_never_overwritten`** [L75-82]: `def test_existing_data_files_never_overwritten(self)`
- **test `MigrationTests.test_pointer_file_from_installer_is_followed`** [L84-91]: `def test_pointer_file_from_installer_is_followed(self)`
- **test `MigrationTests.test_nothing_to_migrate_and_dev_checkout`** [L93-99]: `def test_nothing_to_migrate_and_dev_checkout(self)`

