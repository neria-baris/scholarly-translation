# `scholarly_translation/update/manifest.py`

- Source: [scholarly_translation/update/manifest.py](../../../../../scholarly_translation/update/manifest.py)
- Kind: python
- Lines: 227

## Module docstring

> Release manifest: schema, Ed25519 signature check, path/URL/version rules.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `cryptography` (lines 138, 139)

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

- [scholarly_translation/update/updater.py](updater.py.md) (line 31, import)
- [scripts/release/build_release.py](../../scripts/release/build_release.py.md) (line 34, import)
- [tests/update/__init__.py](../../tests/update/__init__.py.md) (line 10, import)
- [tests/update/test_launcher_run.py](../../tests/update/test_launcher_run.py.md) (line 15, import)
- [tests/update/test_manifest.py](../../tests/update/test_manifest.py.md) (line 5, import)
- [tests/update/test_release_scripts.py](../../tests/update/test_release_scripts.py.md) (line 15, import)
- [tests/update/test_updater.py](../../tests/update/test_updater.py.md) (line 10, import)

## Top-level constants

- `ALLOWED_HOSTS`
- `DIST_REPO`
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

- **class `ManifestError(Exception)`** [L54-55] - Manifest, signature, path or URL rejected.
- **function `parse_version`** [L60-64]: `def parse_version(text: str) -> tuple`
- **function `compare_versions`** [L67-69]: `def compare_versions(a: str, b: str) -> int`
- **function `normalize_path`** [L74-95]: `def normalize_path(raw: str) -> str` - Normalise a manifest path to forward slashes; reject anything that could
- **function `is_allowed_url`** [L98-105]: `def is_allowed_url(url: str) -> bool`
- **function `manifest_url`** [L108-109]: `def manifest_url(repo: str = DIST_REPO) -> str`
- **function `signature_url`** [L112-113]: `def signature_url(repo: str = DIST_REPO) -> str`
- **function `file_url`** [L116-117]: `def file_url(repo: str, tag: str, path: str) -> str`
- **function `_decode_signature`** [L122-131]: `def _decode_signature(sig: bytes) -> bytes`
- **function `verify_signature`** [L134-152]: `def verify_signature(data: bytes, sig: bytes, public_key_b64: str | None = None) -> None` - Raise ManifestError unless ``sig`` is a valid Ed25519 signature of data.
- **class `FileEntry`** [L158-160] decorators: @dataclass(frozen=True)
- **class `Manifest`** [L164-171] decorators: @dataclass(frozen=True)
- **function `parse_manifest`** [L174-219]: `def parse_manifest(data: bytes) -> Manifest` - Validate manifest JSON (call only after the signature verified).
- **function `load_verified_manifest`** [L222-227]: `def load_verified_manifest(manifest_bytes: bytes, sig_bytes: bytes, public_key_b64: str | None = None) -> Manifest`

