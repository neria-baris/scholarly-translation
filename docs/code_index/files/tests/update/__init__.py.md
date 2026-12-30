# `tests/update/__init__.py`

- Source: [tests/update/__init__.py](../../../../../tests/update/__init__.py)
- Kind: python
- Lines: 61

## Module docstring

> Offline helpers for the C6 update tests (no network, no real keys).

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 10, via unique basename)
- `from scholarly_translation.update.updater import Response` -> [scholarly_translation/update/updater.py](../../scholarly_translation/update/updater.py.md) (line 11, via unique basename)

### External (third-party)

- `cryptography` (lines 7, 8)

### Standard library

- `base64` (lines 3)
- `hashlib` (lines 4)
- `json` (lines 5)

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

- `REPO`

## Classes and functions

- **function `make_key`** [L16-19]: `def make_key()`
- **function `sha`** [L22-23]: `def sha(data: bytes) -> str`
- **function `make_release`** [L26-35]: `def make_release(version, files, key, notes_he='', notes_en='', min_launcher=1)` - files: {path: bytes}. Returns (manifest_bytes, sig_bytes).
- **class `FakeTransport`** [L38-61] - Serves URL -> bytes; ``redirects`` maps URL -> final URL reported.
- **method `FakeTransport.__init__`** [L41-44]: `def __init__(self, routes=None, redirects=None)`
- **method `FakeTransport.get`** [L46-53]: `def get(self, url, timeout, max_bytes)`
- **method `FakeTransport.release_routes`** [L55-61]: `def release_routes(self, version, files, key, **kw)`

