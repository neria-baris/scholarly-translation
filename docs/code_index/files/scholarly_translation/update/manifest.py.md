# `scholarly_translation/update/manifest.py`

- Source: [scholarly_translation/update/manifest.py](../../../../../scholarly_translation/update/manifest.py)
- Kind: python
- Lines: 228

## Module docstring

> Release manifest: schema, Ed25519 signature check, path/URL/version rules.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `cryptography` (lines 139, 140)

### Standard library

- `__future__` (lines 7)
- `base64` (lines 9)
- `binascii` (lines 10)
- `dataclasses` (lines 13)
- `json` (lines 11)
- `re` (lines 12)
- `urllib` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/update/updater.py](updater.py.md) (line 30, import)
- [scripts/release/build_release.py](../../scripts/release/build_release.py.md) (line 34, import)
- [tests/update/__init__.py](../../tests/update/__init__.py.md) (line 10, import)
- [tests/update/test_manifest.py](../../tests/update/test_manifest.py.md) (line 5, import)
- [tests/update/test_release_scripts.py](../../tests/update/test_release_scripts.py.md) (line 14, import)
- [tests/update/test_updater.py](../../tests/update/test_updater.py.md) (line 8, import)

## Top-level constants

- `ALLOWED_HOSTS`
- `DIST_REPO`
- `LAUNCHER_VERSION`
- `MAX_FILE_BYTES`
- `MAX_MANIFEST_BYTES`
- `PUBLIC_KEY_B64`
- `RUNTIME_PACKAGE_DIR`
- `RUNTIME_ROOT_FILES`
- `SCHEMA`
- `_DRIVE_RE`
- `_SHA_RE`
- `_VERSION_RE`

## Classes and functions

- **class `ManifestError(Exception)`** [L55-56] - Manifest, signature, path or URL rejected.
- **function `parse_version`** [L61-65]: `def parse_version(text: str) -> tuple`
- **function `compare_versions`** [L68-70]: `def compare_versions(a: str, b: str) -> int`
- **function `normalize_path`** [L75-96]: `def normalize_path(raw: str) -> str` - Normalise a manifest path to forward slashes; reject anything that could
- **function `is_allowed_url`** [L99-106]: `def is_allowed_url(url: str) -> bool`
- **function `manifest_url`** [L109-110]: `def manifest_url(repo: str = DIST_REPO) -> str`
- **function `signature_url`** [L113-114]: `def signature_url(repo: str = DIST_REPO) -> str`
- **function `file_url`** [L117-118]: `def file_url(repo: str, tag: str, path: str) -> str`
- **function `_decode_signature`** [L123-132]: `def _decode_signature(sig: bytes) -> bytes`
- **function `verify_signature`** [L135-153]: `def verify_signature(data: bytes, sig: bytes, public_key_b64: str | None = None) -> None` - Raise ManifestError unless ``sig`` is a valid Ed25519 signature of data.
- **class `FileEntry`** [L159-161] decorators: @dataclass(frozen=True)
- **class `Manifest`** [L165-172] decorators: @dataclass(frozen=True)
- **function `parse_manifest`** [L175-220]: `def parse_manifest(data: bytes) -> Manifest` - Validate manifest JSON (call only after the signature verified).
- **function `load_verified_manifest`** [L223-228]: `def load_verified_manifest(manifest_bytes: bytes, sig_bytes: bytes, public_key_b64: str | None = None) -> Manifest`

