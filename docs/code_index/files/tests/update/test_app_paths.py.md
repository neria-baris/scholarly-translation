# `tests/update/test_app_paths.py`

- Source: [tests/update/test_app_paths.py](../../../../../tests/update/test_app_paths.py)
- Kind: python
- Lines: 158

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 9, via unique basename)
- `from scholarly_translation.account import drive_library, google_auth, openai_auth` -> [scholarly_translation/account/drive_library.py](../../scholarly_translation/account/drive_library.py.md), [scholarly_translation/account/google_auth.py](../../scholarly_translation/account/google_auth.py.md), [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 29, via unique basename) (inside a function)
- `from scholarly_translation.update import updater` -> [scholarly_translation/update/updater.py](../../scholarly_translation/update/updater.py.md) (line 30, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 7)
- `ssl` (lines 1)
- `sys` (lines 2)
- `tempfile` (lines 3)
- `types` (lines 4)
- `unittest` (lines 5, 6)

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

- **class `TlsContextTests(unittest.TestCase)`** [L12-50]
- **test `TlsContextTests.test_operating_system_store_is_used_when_truststore_is_installed`** [L13-18]: `def test_operating_system_store_is_used_when_truststore_is_installed(self)`
- **test `TlsContextTests.test_the_certificate_and_host_are_always_verified`** [L20-26]: `def test_the_certificate_and_host_are_always_verified(self)`
- **test `TlsContextTests.test_every_outgoing_request_uses_it`** [L28-50]: `def test_every_outgoing_request_uses_it(self)`
- **class `DataRootTests(unittest.TestCase)`** [L53-93]
- **method `DataRootTests.setUp`** [L54-57]: `def setUp(self)`
- **method `DataRootTests.installed`** [L59-64]: `def installed(self, version='1.0.0')`
- **test `DataRootTests.test_dev_checkout_keeps_repo_outputs`** [L66-71]: `def test_dev_checkout_keeps_repo_outputs(self)`
- **test `DataRootTests.test_installed_uses_data_folder_and_version_from_folder`** [L73-77]: `def test_installed_uses_data_folder_and_version_from_folder(self)`
- **test `DataRootTests.test_app_folder_without_marker_is_not_an_install`** [L79-82]: `def test_app_folder_without_marker_is_not_an_install(self)`
- **test `DataRootTests.test_env_override_wins`** [L84-87]: `def test_env_override_wins(self)`
- **test `DataRootTests.test_heartbeat_written_next_to_marker`** [L89-93]: `def test_heartbeat_written_next_to_marker(self)`
- **class `MigrationTests(DataRootTests)`** [L96-154]
- **test `MigrationTests.test_copies_once_never_deletes_and_is_idempotent`** [L97-115]: `def test_copies_once_never_deletes_and_is_idempotent(self)`
- **test `MigrationTests.test_existing_data_files_never_overwritten`** [L117-124]: `def test_existing_data_files_never_overwritten(self)`
- **test `MigrationTests.test_interrupted_copy_leaves_no_cut_file`** [L126-137]: `def test_interrupted_copy_leaves_no_cut_file(self)`
- **test `MigrationTests.test_pointer_file_from_installer_is_followed`** [L139-146]: `def test_pointer_file_from_installer_is_followed(self)`
- **test `MigrationTests.test_nothing_to_migrate_and_dev_checkout`** [L148-154]: `def test_nothing_to_migrate_and_dev_checkout(self)`

