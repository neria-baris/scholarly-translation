# `scholarly_translation/update/updater.py`

- Source: [scholarly_translation/update/updater.py](../../../../../scholarly_translation/update/updater.py)
- Kind: python
- Lines: 473

## Module docstring

> Background update check, staging, switch and rollback.

## Imports

### Internal (repo files)

- `from .. import app_paths` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 29, via relative)
- `from . import manifest` -> [scholarly_translation/update/manifest.py](manifest.py.md) (line 30, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 13)
- `argparse` (lines 15)
- `dataclasses` (lines 25)
- `datetime` (lines 26)
- `hashlib` (lines 16)
- `json` (lines 17)
- `os` (lines 18)
- `pathlib` (lines 27)
- `shutil` (lines 19)
- `sys` (lines 20)
- `threading` (lines 21)
- `time` (lines 22)
- `urllib` (lines 23, 24)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 53, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 60, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1515, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 98, import)
- [tests/update/__init__.py](../../tests/update/__init__.py.md) (line 11, import)
- [tests/update/test_updater.py](../../tests/update/test_updater.py.md) (line 9, import)

## Top-level constants

- `CURRENT_FILE`
- `KEEP_VERSIONS`
- `LOG_NAME`
- `MANIFEST_NAME`
- `PREVIOUS_FILE`
- `SETTINGS_REL`
- `SHORT_TIMEOUT`
- `SIGNATURE_NAME`
- `STAGED_FILE`
- `STATUS_FILE`

## Classes and functions

- **class `UpdateError(Exception)`** [L44-45]
- **class `Response`** [L49-52] decorators: @dataclass
- **class `UrllibTransport`** [L55-69] - HTTPS GET that refuses redirects to hosts outside the allow-list.
- **class `UrllibTransport._Redirects(urllib.request.HTTPRedirectHandler)`** [L58-62]
- **method `UrllibTransport._Redirects.redirect_request`** [L59-62]: `def redirect_request(self, req, fp, code, msg, headers, newurl)`
- **method `UrllibTransport.get`** [L64-69]: `def get(self, url: str, timeout: float, max_bytes: int) -> Response`
- **class `UpdateStatus`** [L73-88] decorators: @dataclass
- **method `UpdateStatus.to_dict`** [L87-88]: `def to_dict(self) -> dict`
- **function `sha256_file`** [L91-96]: `def sha256_file(path: Path) -> str`
- **function `_safe_join`** [L99-103]: `def _safe_join(base: Path, relative: str) -> Path`
- **function `_utc`** [L106-107]: `def _utc(clock) -> str`
- **function `app_dir`** [L112-113]: `def app_dir(root: Path) -> Path`
- **function `load_status`** [L116-122]: `def load_status(root: Path) -> UpdateStatus`
- **function `save_status`** [L125-126]: `def save_status(root: Path, status: UpdateStatus) -> None`
- **function `settings_path`** [L129-130]: `def settings_path(data_dir: Path) -> Path`
- **function `get_auto_update`** [L133-138]: `def get_auto_update(data_dir: Path) -> bool`
- **function `set_auto_update`** [L141-142]: `def set_auto_update(data_dir: Path, enabled: bool) -> None`
- **function `write_log`** [L145-151]: `def write_log(data_dir: Path, message: str, clock=time.time) -> None`
- **function `version_dirs`** [L154-158]: `def version_dirs(root: Path) -> list`
- **function `prune_versions`** [L161-182]: `def prune_versions(root: Path, keep=KEEP_VERSIONS) -> list` - Keep the current and previous versions (at most ``keep``), staged one
- **function `choose_rollback_target`** [L185-190]: `def choose_rollback_target(current: str | None, previous: str | None, existing) -> str | None` - Pure rollback selection: the previous version if it is distinct from
- **class `Updater`** [L195-310]
- **method `Updater.__init__`** [L196-209]: `def __init__(self, root: Path, *, transport=None, clock=time.time, public_key_b64=None, dist_repo: str = mf.DIST_REPO, data_dir: Path | None = None, current: str | None = None, timeout: float = SHORT_TIMEOUT)`
- **method `Updater.app`** [L212-213]: `def app(self) -> Path` decorators: @property
- **method `Updater.current_version`** [L215-216]: `def current_version(self) -> str`
- **method `Updater.auto_update_enabled`** [L218-219]: `def auto_update_enabled(self) -> bool`
- **method `Updater.set_auto_update`** [L221-222]: `def set_auto_update(self, enabled: bool) -> None`
- **method `Updater.status`** [L224-230]: `def status(self) -> UpdateStatus`
- **method `Updater._fetch`** [L233-243]: `def _fetch(self, url: str, max_bytes: int) -> bytes`
- **method `Updater.check`** [L246-256]: `def check(self) -> UpdateStatus`
- **method `Updater._check`** [L258-277]: `def _check(self, status: UpdateStatus) -> None`
- **method `Updater._stage`** [L280-310]: `def _stage(self, manifest: mf.Manifest, manifest_bytes: bytes, sig: bytes) -> None`
- **function `verify_staged`** [L315-348]: `def verify_staged(root: Path, public_key_b64: str | None = None) -> dict` - Re-verify the staged folder from disk. Returns
- **function `reject_staged`** [L351-368]: `def reject_staged(root: Path, reason: str, clock=time.time) -> None` - Drop the staged version (verification or pip failed); stay on current.
- **function `switch_to_staged`** [L371-394]: `def switch_to_staged(root: Path, clock=time.time, public_key_b64: str | None = None) -> dict` - Atomically make the staged version current (previous is kept).
- **function `rollback`** [L397-414]: `def rollback(root: Path, reason: str, clock=time.time) -> dict` - The new version did not start: switch back to the previous one.
- **function `ui_status`** [L419-424]: `def ui_status(code_root: Path | None = None) -> dict | None` - Status for the UI, or None for a development checkout (no updates).
- **function `start_background_check`** [L427-435]: `def start_background_check(code_root: Path | None = None, **kwargs) -> threading.Thread | None` - Fire-and-forget check at app start. No-op in a development checkout.
- **function `main`** [L440-469]: `def main(argv=None) -> int`

