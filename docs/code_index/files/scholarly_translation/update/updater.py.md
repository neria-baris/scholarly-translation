# `scholarly_translation/update/updater.py`

- Source: [scholarly_translation/update/updater.py](../../../../../scholarly_translation/update/updater.py)
- Kind: python
- Lines: 511

## Module docstring

> Background update check, staging, switch and rollback.

## Imports

### Internal (repo files)

- `from .. import app_paths` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 30, via relative)
- `from . import manifest` -> [scholarly_translation/update/manifest.py](manifest.py.md) (line 31, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 13)
- `argparse` (lines 15)
- `dataclasses` (lines 26)
- `datetime` (lines 27)
- `hashlib` (lines 16)
- `json` (lines 17)
- `os` (lines 18)
- `pathlib` (lines 28)
- `re` (lines 19)
- `shutil` (lines 20)
- `sys` (lines 21)
- `threading` (lines 22)
- `time` (lines 23)
- `urllib` (lines 24, 25)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 41, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 48, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1276, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 98, import)
- [tests/update/__init__.py](../../tests/update/__init__.py.md) (line 11, import)
- [tests/update/test_app_paths.py](../../tests/update/test_app_paths.py.md) (line 30, import)
- [tests/update/test_updater.py](../../tests/update/test_updater.py.md) (line 11, import)

## Top-level constants

- `CURRENT_FILE`
- `KEEP_VERSIONS`
- `LOG_NAME`
- `MANIFEST_NAME`
- `PIP_FILE`
- `PREVIOUS_FILE`
- `SETTINGS_REL`
- `SHORT_TIMEOUT`
- `SIGNATURE_NAME`
- `STAGED_FILE`
- `STATUS_FILE`

## Classes and functions

- **class `UpdateError(Exception)`** [L46-47]
- **class `Response`** [L51-54] decorators: @dataclass
- **class `UrllibTransport`** [L57-72] - HTTPS GET that refuses redirects to hosts outside the allow-list.
- **class `UrllibTransport._Redirects(urllib.request.HTTPRedirectHandler)`** [L60-64]
- **method `UrllibTransport._Redirects.redirect_request`** [L61-64]: `def redirect_request(self, req, fp, code, msg, headers, newurl)`
- **method `UrllibTransport.get`** [L66-72]: `def get(self, url: str, timeout: float, max_bytes: int) -> Response`
- **class `UpdateStatus`** [L76-91] decorators: @dataclass
- **method `UpdateStatus.to_dict`** [L90-91]: `def to_dict(self) -> dict`
- **function `sha256_file`** [L94-99]: `def sha256_file(path: Path) -> str`
- **function `_safe_join`** [L102-106]: `def _safe_join(base: Path, relative: str) -> Path`
- **function `_utc`** [L109-110]: `def _utc(clock) -> str`
- **function `app_dir`** [L115-116]: `def app_dir(root: Path) -> Path`
- **function `load_status`** [L119-125]: `def load_status(root: Path) -> UpdateStatus`
- **function `save_status`** [L128-129]: `def save_status(root: Path, status: UpdateStatus) -> None`
- **function `launcher_version`** [L132-140]: `def launcher_version(root: Path) -> int` - The version run-ui.ps1 in the install root states: only Setup replaces that file, so the
- **function `last_pip_sha256`** [L143-147]: `def last_pip_sha256(root: Path) -> str | None`
- **function `settings_path`** [L150-151]: `def settings_path(data_dir: Path) -> Path`
- **function `get_auto_update`** [L154-159]: `def get_auto_update(data_dir: Path) -> bool`
- **function `set_auto_update`** [L162-163]: `def set_auto_update(data_dir: Path, enabled: bool) -> None`
- **function `write_log`** [L166-172]: `def write_log(data_dir: Path, message: str, clock=time.time) -> None`
- **function `version_dirs`** [L175-179]: `def version_dirs(root: Path) -> list`
- **function `prune_versions`** [L182-203]: `def prune_versions(root: Path, keep=KEEP_VERSIONS) -> list` - Keep the current and previous versions (at most ``keep``), staged one
- **function `choose_rollback_target`** [L206-211]: `def choose_rollback_target(current: str | None, previous: str | None, existing) -> str | None` - Pure rollback selection: the previous version if it is distinct from
- **class `Updater`** [L216-336]
- **method `Updater.__init__`** [L217-230]: `def __init__(self, root: Path, *, transport=None, clock=time.time, public_key_b64=None, dist_repo: str = mf.DIST_REPO, data_dir: Path | None = None, current: str | None = None, timeout: float = SHORT_TIMEOUT)`
- **method `Updater.app`** [L233-234]: `def app(self) -> Path` decorators: @property
- **method `Updater.current_version`** [L236-237]: `def current_version(self) -> str`
- **method `Updater.auto_update_enabled`** [L239-240]: `def auto_update_enabled(self) -> bool`
- **method `Updater.set_auto_update`** [L242-243]: `def set_auto_update(self, enabled: bool) -> None`
- **method `Updater.status`** [L245-252]: `def status(self) -> UpdateStatus`
- **method `Updater._fetch`** [L255-265]: `def _fetch(self, url: str, max_bytes: int) -> bytes`
- **method `Updater.check`** [L268-278]: `def check(self) -> UpdateStatus`
- **method `Updater._check`** [L280-303]: `def _check(self, status: UpdateStatus) -> None`
- **method `Updater._stage`** [L306-336]: `def _stage(self, manifest: mf.Manifest, manifest_bytes: bytes, sig: bytes) -> None`
- **function `verify_staged`** [L341-376]: `def verify_staged(root: Path, public_key_b64: str | None = None) -> dict` - Re-verify the staged folder from disk. Returns
- **function `reject_staged`** [L379-396]: `def reject_staged(root: Path, reason: str, clock=time.time) -> None` - Drop the staged version (verification or pip failed); stay on current.
- **function `switch_to_staged`** [L399-422]: `def switch_to_staged(root: Path, clock=time.time, public_key_b64: str | None = None) -> dict` - Atomically make the staged version current (previous is kept).
- **function `rollback`** [L425-446]: `def rollback(root: Path, reason: str, clock=time.time) -> dict` - The new version did not start: switch back to the previous one.
- **function `ui_status`** [L451-456]: `def ui_status(code_root: Path | None = None) -> dict | None` - Status for the UI, or None for a development checkout (no updates).
- **function `start_background_check`** [L459-467]: `def start_background_check(code_root: Path | None = None, **kwargs) -> threading.Thread | None` - Fire-and-forget check at app start. No-op in a development checkout.
- **function `main`** [L472-507]: `def main(argv=None) -> int`

