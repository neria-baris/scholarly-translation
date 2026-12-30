# `tests/account/test_drive_library.py`

- Source: [tests/account/test_drive_library.py](../../../../../tests/account/test_drive_library.py)
- Kind: python
- Lines: 373

## Module docstring

> Offline tests for the Drive library sync (in-memory fake Drive, no network).

## Imports

### Internal (repo files)

- `from scholarly_translation.account import drive_library` -> [scholarly_translation/account/drive_library.py](../../scholarly_translation/account/drive_library.py.md) (line 9, via unique basename)
- `from scholarly_translation.account.drive_library import DriveError, DriveLibrary, DriveNetworkError, DriveQuotaError, SyncConflict` -> [scholarly_translation/account/drive_library.py](../../scholarly_translation/account/drive_library.py.md) (line 10, via unique basename)
- `from scholarly_translation.account.google_auth import SignedOut` -> [scholarly_translation/account/google_auth.py](../../scholarly_translation/account/google_auth.py.md) (line 13, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 2)
- `pathlib` (lines 7)
- `re` (lines 3)
- `shutil` (lines 253, 281)
- `tempfile` (lines 4)
- `unittest` (lines 5)
- `urllib` (lines 6)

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

- `JOB_A`
- `JOB_B`
- `TOKEN_1`
- `TOKEN_2`

## Classes and functions

- **class `FakeDrive`** [L21-111] - Implements the transport subset DriveLibrary uses.
- **method `FakeDrive.__init__`** [L24-30]: `def __init__(self, valid_tokens=(TOKEN_1,))`
- **method `FakeDrive._id`** [L32-34]: `def _id(self)`
- **method `FakeDrive._gate`** [L36-44]: `def _gate(self, token)`
- **method `FakeDrive.json`** [L46-63]: `def json(self, method, url, token, body=None)`
- **method `FakeDrive._meta`** [L66-67]: `def _meta(f)` decorators: @staticmethod
- **method `FakeDrive._match`** [L70-77]: `def _match(f, q)` decorators: @staticmethod
- **method `FakeDrive._upload`** [L79-96]: `def _upload(self, kind, method, url, token, metadata, path)`
- **method `FakeDrive.upload_multipart`** [L98-99]: `def upload_multipart(self, method, url, token, metadata, path)`
- **method `FakeDrive.upload_resumable`** [L101-102]: `def upload_resumable(self, method, url, token, metadata, path)`
- **method `FakeDrive.download`** [L104-111]: `def download(self, url, token, dest)`
- **function `make_job`** [L114-126]: `def make_job(root: Path, job_id, filename='book.pdf', extra=None, status='completed')`
- **function `snapshot`** [L129-130]: `def snapshot(folder: Path)`
- **class `DriveLibraryTests(unittest.TestCase)`** [L133-369]
- **method `DriveLibraryTests.setUp`** [L134-142]: `def setUp(self)`
- **method `DriveLibraryTests.access_token`** [L144-146]: `def access_token(self)`
- **method `DriveLibraryTests.lib`** [L148-149]: `def lib(self)`
- **method `DriveLibraryTests.names`** [L151-152]: `def names(self)`
- **test `DriveLibraryTests.test_first_sync_creates_folders_and_files`** [L154-168]: `def test_first_sync_creates_folders_and_files(self)`
- **test `DriveLibraryTests.test_resync_skips_unchanged`** [L170-177]: `def test_resync_skips_unchanged(self)`
- **test `DriveLibraryTests.test_changed_file_updates_same_drive_id`** [L179-189]: `def test_changed_file_updates_same_drive_id(self)`
- **test `DriveLibraryTests.test_large_file_uses_resumable`** [L191-196]: `def test_large_file_uses_resumable(self)`
- **test `DriveLibraryTests.test_folder_rediscovered_by_app_properties`** [L198-207]: `def test_folder_rediscovered_by_app_properties(self)`
- **test `DriveLibraryTests.test_incomplete_jobs_not_uploaded`** [L209-212]: `def test_incomplete_jobs_not_uploaded(self)`
- **test `DriveLibraryTests.test_list_remote`** [L214-222]: `def test_list_remote(self)`
- **test `DriveLibraryTests.test_partly_uploaded_book_is_not_offered_as_complete`** [L224-237]: `def test_partly_uploaded_book_is_not_offered_as_complete(self)`
- **test `DriveLibraryTests.test_list_remote_falls_back_to_job_json`** [L239-247]: `def test_list_remote_falls_back_to_job_json(self)`
- **test `DriveLibraryTests.test_restore_into_empty_root`** [L249-259]: `def test_restore_into_empty_root(self)`
- **test `DriveLibraryTests.test_restore_conflict_leaves_local_untouched`** [L261-267]: `def test_restore_conflict_leaves_local_untouched(self)`
- **test `DriveLibraryTests.test_unsafe_job_id_rejected`** [L269-273]: `def test_unsafe_job_id_rejected(self)`
- **test `DriveLibraryTests.test_restore_integrity_failure_cleans_up`** [L275-286]: `def test_restore_integrity_failure_cleans_up(self)`
- **test `DriveLibraryTests.test_401_then_success_after_refresh`** [L288-294]: `def test_401_then_success_after_refresh(self)`
- **test `DriveLibraryTests.test_401_invalidates_cached_token_before_retry`** [L296-304]: `def test_401_invalidates_cached_token_before_retry(self)`
- **test `DriveLibraryTests.test_401_twice_raises_signed_out`** [L306-315]: `def test_401_twice_raises_signed_out(self)`
- **test `DriveLibraryTests.test_403_quota`** [L317-325]: `def test_403_quota(self)`
- **test `DriveLibraryTests.test_network_error_leaves_local_untouched`** [L327-336]: `def test_network_error_leaves_local_untouched(self)`
- **test `DriveLibraryTests.test_one_failed_job_does_not_stop_others`** [L338-351]: `def test_one_failed_job_does_not_stop_others(self)`
- **test `DriveLibraryTests.test_server_error_is_network_error`** [L353-356]: `def test_server_error_is_network_error(self)`
- **test `DriveLibraryTests.test_token_never_in_messages`** [L358-369]: `def test_token_never_in_messages(self)`

