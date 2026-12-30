# `scripts/release/sign_manifest.py`

- Source: [scripts/release/sign_manifest.py](../../../../../scripts/release/sign_manifest.py)
- Kind: python
- Lines: 95

## Module docstring

> Sign manifest.json with the owner's offline Ed25519 key, or create a key.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `cryptography` (lines 33, 34, 56)

### Standard library

- `__future__` (lines 12)
- `argparse` (lines 14)
- `base64` (lines 15)
- `os` (lines 16)
- `pathlib` (lines 18)
- `sys` (lines 17)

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

- `REPO_ROOT`

## Classes and functions

- **class `SigningError(Exception)`** [L23-24]
- **function `_inside_repo`** [L27-28]: `def _inside_repo(path: Path, repo_root: Path) -> bool`
- **function `generate_key`** [L31-51]: `def generate_key(out: Path, repo_root: Path = REPO_ROOT) -> str` - Write a new keypair outside the repo; return the public key (base64).
- **function `sign_file`** [L54-69]: `def sign_file(manifest: Path, key_path: Path, repo_root: Path = REPO_ROOT) -> Path` - Write ``<manifest>.sig`` (base64 Ed25519 signature of the exact bytes).
- **function `main`** [L72-91]: `def main(argv=None) -> int`

