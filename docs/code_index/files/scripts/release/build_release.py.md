# `scripts/release/build_release.py`

- Source: [scripts/release/build_release.py](../../../../../scripts/release/build_release.py)
- Kind: python
- Lines: 285

## Module docstring

> Prepare a release of the runtime files for the public distribution repo.

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 34, via sys.path edit)

### External (third-party)

- none

### Standard library

- `__future__` (lines 17)
- `argparse` (lines 19)
- `hashlib` (lines 20)
- `json` (lines 21)
- `os` (lines 22)
- `pathlib` (lines 28)
- `shutil` (lines 23)
- `subprocess` (lines 24)
- `sys` (lines 25)
- `tempfile` (lines 26)
- `zipfile` (lines 27)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 32: `str(REPO_ROOT)` -> `.`

## Imported by

- none

## Top-level constants

- `CSC_CANDIDATES`
- `DIST_REPO_PLACEHOLDER`
- `DIST_TEMPLATE_DIR`
- `REPO_ROOT`
- `SETUP_EXE_NAME`
- `SETUP_EXE_SOURCES`
- `SETUP_ZIP_NAME`
- `ZIP_TIMESTAMP`

## Classes and functions

- **class `ReleaseError(Exception)`** [L50-51]
- **function `is_runtime_path`** [L54-63]: `def is_runtime_path(path: str) -> bool` - The runtime allow-list. Anything else (audit/, docs/, tests/, outputs/,
- **function `_git`** [L66-70]: `def _git(args: list, repo: Path, *, text: bool = True)`
- **function `list_runtime_files`** [L73-75]: `def list_runtime_files(repo: Path, ref: str = 'HEAD') -> list`
- **function `assert_clean`** [L78-89]: `def assert_clean(repo: Path) -> None` - Fail when allow-listed paths are modified, staged or untracked.
- **function `read_blob`** [L92-93]: `def read_blob(repo: Path, path: str, ref: str = 'HEAD') -> bytes`
- **function `build_manifest`** [L96-111]: `def build_manifest(version: str, blobs: dict, notes_he: str, notes_en: str, min_launcher: int) -> bytes`
- **function `write_setup_zip`** [L114-122]: `def write_setup_zip(path: Path, blobs: dict, version: str) -> None`
- **function `template_files`** [L125-136]: `def template_files(repo: Path, dist_repo: str, ref: str = 'HEAD') -> dict` - Committed distribution-repo template files, keyed by their path in the
- **function `export_to_checkout`** [L139-148]: `def export_to_checkout(dist: Path, blobs: dict, templates: dict | None = None) -> None` - Replace the runtime paths in the distribution checkout and write the
- **function `find_csc`** [L151-159]: `def find_csc() -> Path | None`
- **function `_file_version`** [L162-164]: `def _file_version(version: str) -> str`
- **function `build_setup_exe`** [L167-199]: `def build_setup_exe(zip_path: Path, exe_path: Path, version: str, csc: Path | None = None) -> Path` - Compile the self-extracting Setup.exe with the Setup zip embedded.
- **function `owner_commands`** [L202-214]: `def owner_commands(version: str, dist: Path, out_dir: Path, dist_repo: str, with_exe: bool = True) -> list`
- **function `_inside`** [L217-218]: `def _inside(child: Path, parent: Path) -> bool`
- **function `run`** [L221-263]: `def run(args, repo: Path = REPO_ROOT, out=print) -> int`
- **function `main`** [L266-281]: `def main(argv=None) -> int`

