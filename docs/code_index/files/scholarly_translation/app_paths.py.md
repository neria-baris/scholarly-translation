# `scholarly_translation/app_paths.py`

- Source: [scholarly_translation/app_paths.py](../../../../scholarly_translation/app_paths.py)
- Kind: python
- Lines: 214

## Module docstring

> Where the app and the user's data live (development checkout vs. installed).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 16)
- `fcntl` (lines 120)
- `msvcrt` (lines 116)
- `os` (lines 18)
- `pathlib` (lines 23)
- `re` (lines 19)
- `shutil` (lines 20)
- `threading` (lines 21)
- `time` (lines 22)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/account/openai_auth.py](account/openai_auth.py.md) (line 416, import)
- [scholarly_translation/comics/pipeline.py](comics/pipeline.py.md) (line 35, import)
- [scholarly_translation/ui/web_ui.py](ui/web_ui.py.md) (line 24, import)
- [scholarly_translation/update/updater.py](update/updater.py.md) (line 29, import)
- [tests/ui/test_single_instance.py](../tests/ui/test_single_instance.py.md) (line 7, import)
- [tests/ui/test_update_ui.py](../tests/ui/test_update_ui.py.md) (line 13, import)
- [tests/update/test_app_paths.py](../tests/update/test_app_paths.py.md) (line 5, import)
- [tests/update/test_launcher_scripts.py](../tests/update/test_launcher_scripts.py.md) (line 7, import)
- [tests/update/test_updater.py](../tests/update/test_updater.py.md) (line 7, import)

## Top-level constants

- `APP_FOLDER_NAME`
- `DATA_ROOT_ENV`
- `DEV_VERSION`
- `HEARTBEAT_NAME`
- `INSTALL_MARKER`
- `LEGACY_POINTER_NAME`
- `MIGRATION_MARKER`
- `REPO_ROOT`
- `VERSION_RE`
- `_SKIP_TOP_LEVEL`

## Classes and functions

- **function `detect_install_root`** [L37-45]: `def detect_install_root(code_root: Path | None = None) -> Path | None` - The install root when this code runs from ``<root>/app/<version>`` and
- **function `install_root`** [L48-49]: `def install_root(code_root: Path | None = None) -> Path | None`
- **function `default_install_root`** [L52-57]: `def default_install_root(environ=None) -> Path` - Where install.ps1 places a new installation.
- **function `data_root_for_install`** [L60-63]: `def data_root_for_install(root: Path, environ=None) -> Path`
- **function `data_root`** [L66-75]: `def data_root(code_root: Path | None = None, environ=None) -> Path` - Env override, else installed ``<root>/data``, else ``<repo>/outputs``.
- **function `current_version`** [L78-83]: `def current_version(code_root: Path | None = None) -> str` - The version folder name when installed, else the development marker.
- **function `atomic_write_text`** [L86-91]: `def atomic_write_text(path: Path, text: str) -> None`
- **function `read_pointer`** [L94-100]: `def read_pointer(path: Path) -> str | None` - A one-line version pointer file (current.txt etc.), validated.
- **function `claim_single_instance`** [L105-125]: `def claim_single_instance(folder: Path)` - One server per data folder. Two servers would each keep their own
- **function `heartbeat_path`** [L130-134]: `def heartbeat_path(code_root: Path | None = None) -> Path` - Next to install.marker when installed (the launcher reads it there).
- **function `write_heartbeat`** [L137-145]: `def write_heartbeat(code_root: Path | None = None, clock=time.time) -> Path | None` - Record that the app is up. Call once from web_ui main after the server
- **function `start_heartbeat_thread`** [L148-156]: `def start_heartbeat_thread(interval: float = 10.0, code_root: Path | None = None) -> threading.Thread`
- **function `_legacy_candidates`** [L164-177]: `def _legacy_candidates(root: Path | None, legacy: Path | None) -> list[Path]`
- **function `migrate_legacy_outputs`** [L180-214]: `def migrate_legacy_outputs(code_root: Path | None = None, *, data: Path | None = None, legacy: Path | None = None, root: Path | None = None) -> dict` - Copy an older ``outputs`` folder into data/ once. Never deletes or

