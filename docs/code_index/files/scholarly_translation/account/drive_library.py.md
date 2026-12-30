# `scholarly_translation/account/drive_library.py`

- Source: [scholarly_translation/account/drive_library.py](../../../../../scholarly_translation/account/drive_library.py)
- Kind: python
- Lines: 477

## Module docstring

> Drive library sync (CLOUD-LIBRARY C2): keeps completed translation jobs in
> the user's own Google Drive (scope drive.file), via Drive REST v3 over urllib.

## Imports

### Internal (repo files)

- `from scholarly_translation.account.google_auth import SignedOut` -> [scholarly_translation/account/google_auth.py](google_auth.py.md) (line 34, via unique basename)

### External (third-party)

- none

### Standard library

- `__future__` (lines 17)
- `dataclasses` (lines 30)
- `hashlib` (lines 19)
- `json` (lines 20)
- `os` (lines 21)
- `pathlib` (lines 31)
- `re` (lines 22)
- `shutil` (lines 23)
- `tempfile` (lines 24)
- `time` (lines 25)
- `typing` (lines 32)
- `urllib` (lines 26, 27, 28)
- `uuid` (lines 29)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 35, import)
- [tests/account/test_drive_library.py](../../tests/account/test_drive_library.py.md) (line 9, import)
- [tests/account/test_drive_library.py](../../tests/account/test_drive_library.py.md) (line 10, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 22, import)

## Top-level constants

- `API`
- `APP_FOLDER_NAME`
- `CHUNK_SIZE`
- `FOLDER_MIME`
- `LIBRARY_PROP`
- `QUOTA_REASONS`
- `RESUMABLE_THRESHOLD`
- `SYNC_FILES`
- `TIMEOUT`
- `UPLOAD_API`
- `_SAFE_JOB_ID`

## Classes and functions

- **class `DriveError(Exception)`** [L56-59]
- **method `DriveError.__init__`** [L57-59]: `def __init__(self, message: str, status: Optional[int] = None)`
- **class `DriveQuotaError(DriveError)`** [L62-63] - Drive storage quota is exhausted; shown to the user.
- **class `DriveNetworkError(DriveError)`** [L66-67] - Network trouble or a transient server error; retry later.
- **class `SyncConflict(DriveError)`** [L70-71] - A local job with this id already exists; nothing was overwritten.
- **class `RemoteBook`** [L75-79] decorators: @dataclass(frozen=True)
- **class `UrllibTransport`** [L84-163] - Default transport. Every method returns (http_status, parsed_json_dict);
- **method `UrllibTransport.__init__`** [L89-90]: `def __init__(self, timeout: int = TIMEOUT)`
- **method `UrllibTransport._http`** [L92-103]: `def _http(self, method, url, headers, data=None)`
- **method `UrllibTransport._parse`** [L106-111]: `def _parse(raw)` decorators: @staticmethod
- **method `UrllibTransport.json`** [L113-120]: `def json(self, method, url, token, body=None)`
- **method `UrllibTransport.upload_multipart`** [L122-130]: `def upload_multipart(self, method, url, token, metadata, path)`
- **method `UrllibTransport.upload_resumable`** [L132-155]: `def upload_resumable(self, method, url, token, metadata, path)`
- **method `UrllibTransport.download`** [L157-163]: `def download(self, url, token, dest)`
- **function `_sha256`** [L168-173]: `def _sha256(path: Path) -> str`
- **function `_q`** [L176-177]: `def _q(value: str) -> str`
- **function `_error_reason`** [L180-188]: `def _error_reason(body: dict) -> str`
- **function `validate_job_id`** [L191-195]: `def validate_job_id(job_id) -> str`
- **class `DriveLibrary`** [L200-477]
- **method `DriveLibrary.__init__`** [L201-212]: `def __init__(self, access_token: Callable[[], str], jobs_root, transport=None, clock: Callable[[], float] = time.time, invalidate_token: Optional[Callable[[], None]] = None)` - ``invalidate_token`` (e.g. GoogleAccount.invalidate_access_token) is
- **method `DriveLibrary._call`** [L215-235]: `def _call(self, fn)` - fn(token) -> (status, body). Handles 401 (one refresh), quota, network.
- **method `DriveLibrary._check`** [L238-246]: `def _check(status, body)` decorators: @staticmethod
- **method `DriveLibrary._json`** [L248-249]: `def _json(self, method, url, body=None)`
- **method `DriveLibrary._list`** [L251-262]: `def _list(self, q, fields='id,name,description,appProperties')`
- **method `DriveLibrary._ensure_root`** [L265-277]: `def _ensure_root(self) -> str`
- **method `DriveLibrary._job_folders`** [L279-287]: `def _job_folders(self) -> dict`
- **method `DriveLibrary._folder_files`** [L289-297]: `def _folder_files(self, folder_id) -> dict`
- **method `DriveLibrary._read_job`** [L300-309]: `def _read_job(self, job_dir: Path) -> Optional[dict]`
- **method `DriveLibrary.local_completed`** [L311-320]: `def local_completed(self) -> list`
- **method `DriveLibrary._local_files`** [L322-328]: `def _local_files(self, job_dir: Path) -> list`
- **method `DriveLibrary.upload_job`** [L331-367]: `def upload_job(self, job_id, _folders=None) -> str` - Upload one completed local job. Returns 'uploaded' or 'skipped'.
- **method `DriveLibrary._upload`** [L369-374]: `def _upload(self, method, url, metadata, path: Path)`
- **method `DriveLibrary.sync_pending`** [L376-399]: `def sync_pending(self) -> dict` - Upload every local completed job that is not fully in Drive. A
- **method `DriveLibrary.list_remote`** [L402-420]: `def list_remote(self) -> list`
- **method `DriveLibrary._filename_from_job_json`** [L422-437]: `def _filename_from_job_json(self, files, job_id, completed_at)`
- **method `DriveLibrary._fetch`** [L439-441]: `def _fetch(self, file_id, dest: Path)`
- **method `DriveLibrary.download`** [L443-477]: `def download(self, job_id) -> Path` - Restore a Drive job into jobs_root/<job_id>; never overwrites.

