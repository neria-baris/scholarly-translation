# `scholarly_translation/app_paths.py`

- Source: [scholarly_translation/app_paths.py](../../../../scholarly_translation/app_paths.py)
- Kind: python
- Lines: 221

## Module docstring

> Where the app and the user's data live (development checkout vs. installed).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `truststore` (lines 101)

### Standard library

- `__future__` (lines 16)
- `fcntl` (lines 124)
- `msvcrt` (lines 120)
- `os` (lines 18)
- `pathlib` (lines 23)
- `re` (lines 19)
- `shutil` (lines 20)
- `ssl` (lines 99)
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

- [scholarly_translation/account/drive_library.py](account/drive_library.py.md) (line 35, import)
- [scholarly_translation/account/google_auth.py](account/google_auth.py.md) (line 25, import)
- [scholarly_translation/account/openai_auth.py](account/openai_auth.py.md) (line 29, import)
- [scholarly_translation/account/openai_auth.py](account/openai_auth.py.md) (line 435, import)
- [scholarly_translation/comics/pipeline.py](comics/pipeline.py.md) (line 37, import)
- [scholarly_translation/ui/web_ui.py](ui/web_ui.py.md) (line 24, import)
- [scholarly_translation/update/updater.py](update/updater.py.md) (line 30, import)
- [tests/ui/test_single_instance.py](../tests/ui/test_single_instance.py.md) (line 7, import)
- [tests/ui/test_update_ui.py](../tests/ui/test_update_ui.py.md) (line 13, import)
- [tests/update/test_app_paths.py](../tests/update/test_app_paths.py.md) (line 9, import)
- [tests/update/test_launcher_scripts.py](../tests/update/test_launcher_scripts.py.md) (line 7, import)
- [tests/update/test_updater.py](../tests/update/test_updater.py.md) (line 9, import)

## Top-level constants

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

- **function `detect_install_root`** [L36-44]: `def detect_install_root(code_root: Path | None = None) -> Path | None` - The install root when this code runs from ``<root>/app/<version>`` and
- **function `install_root`** [L47-48]: `def install_root(code_root: Path | None = None) -> Path | None`
- **function `data_root_for_install`** [L51-54]: `def data_root_for_install(root: Path, environ=None) -> Path`
- **function `data_root`** [L57-66]: `def data_root(code_root: Path | None = None, environ=None) -> Path` - Env override, else installed ``<root>/data``, else ``<repo>/outputs``.
- **function `current_version`** [L69-74]: `def current_version(code_root: Path | None = None) -> str` - The version folder name when installed, else the development marker.
- **function `atomic_write_text`** [L77-82]: `def atomic_write_text(path: Path, text: str) -> None`
- **function `read_pointer`** [L85-91]: `def read_pointer(path: Path) -> str | None` - A one-line version pointer file (current.txt etc.), validated.
- **function `tls_context`** [L96-104]: `def tls_context()` - Always verifies. Prefers the operating system's certificate store: Python's own check
- **function `claim_single_instance`** [L109-129]: `def claim_single_instance(folder: Path)` - One server per data folder. Two servers would each keep their own
- **function `heartbeat_path`** [L134-138]: `def heartbeat_path(code_root: Path | None = None) -> Path` - Next to install.marker when installed (the launcher reads it there).
- **function `write_heartbeat`** [L141-149]: `def write_heartbeat(code_root: Path | None = None, clock=time.time) -> Path | None` - Record that the app is up. Call once from web_ui main after the server
- **function `start_heartbeat_thread`** [L152-160]: `def start_heartbeat_thread(interval: float = 10.0, code_root: Path | None = None) -> threading.Thread`
- **function `_legacy_candidates`** [L168-181]: `def _legacy_candidates(root: Path | None, legacy: Path | None) -> list[Path]`
- **function `migrate_legacy_outputs`** [L184-221]: `def migrate_legacy_outputs(code_root: Path | None = None, *, data: Path | None = None, legacy: Path | None = None, root: Path | None = None) -> dict` - Copy an older ``outputs`` folder into data/ once. Never deletes or

