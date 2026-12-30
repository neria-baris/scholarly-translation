# `scripts/release/tesseract/build_bundle.py`

- Source: [scripts/release/tesseract/build_bundle.py](../../../../../../scripts/release/tesseract/build_bundle.py)
- Kind: python
- Lines: 84

## Module docstring

> Rebuild scholarly_translation/assets/tesseract/ from the official installer.

## Imports

### Internal (repo files)

- `from strip_pe import strip_file` -> [scripts/release/tesseract/strip_pe.py](strip_pe.py.md) (line 32, via same directory)

### External (third-party)

- none

### Standard library

- `__future__` (lines 14)
- `argparse` (lines 16)
- `hashlib` (lines 17)
- `json` (lines 18)
- `os` (lines 19)
- `pathlib` (lines 25)
- `shutil` (lines 20)
- `subprocess` (lines 21)
- `sys` (lines 22)
- `tempfile` (lines 23)
- `urllib` (lines 24)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 30: `str(HERE)` -> `scripts/release/tesseract`

## Imported by

- none

## Top-level constants

- `BUNDLE`
- `HERE`
- `REPO_ROOT`

## Classes and functions

- **function `sha256`** [L35-36]: `def sha256(path: Path) -> str`
- **function `find_7zip`** [L39-43]: `def find_7zip() -> str`
- **function `main`** [L46-80]: `def main(argv=None) -> int`

