# `tests/update/test_manifest.py`

- Source: [tests/update/test_manifest.py](../../../../../tests/update/test_manifest.py)
- Kind: python
- Lines: 104

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 5, via unique basename)

### External (third-party)

- `tests` (lines 6)

### Standard library

- `base64` (lines 1)
- `json` (lines 2)
- `unittest` (lines 3)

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

- `FILES`

## Classes and functions

- **class `SignatureTests(unittest.TestCase)`** [L14-50]
- **method `SignatureTests.setUp`** [L15-17]: `def setUp(self)`
- **test `SignatureTests.test_valid_manifest_loads`** [L19-23]: `def test_valid_manifest_loads(self)`
- **test `SignatureTests.test_tampered_manifest_rejected`** [L25-28]: `def test_tampered_manifest_rejected(self)`
- **test `SignatureTests.test_bad_signature_rejected`** [L30-36]: `def test_bad_signature_rejected(self)`
- **test `SignatureTests.test_embedded_public_key_rejects_a_foreign_signature`** [L38-40]: `def test_embedded_public_key_rejects_a_foreign_signature(self)`
- **test `SignatureTests.test_embedded_release_key_and_repo_are_real`** [L42-44]: `def test_embedded_release_key_and_repo_are_real(self)`
- **test `SignatureTests.test_requirements_hash_must_match_file`** [L46-50]: `def test_requirements_hash_must_match_file(self)`
- **class `PathTests(unittest.TestCase)`** [L53-74]
- **test `PathTests.test_account_config_ships_as_runtime_root_file`** [L54-55]: `def test_account_config_ships_as_runtime_root_file(self)`
- **test `PathTests.test_rejects_unsafe_paths`** [L57-63]: `def test_rejects_unsafe_paths(self)`
- **test `PathTests.test_backslashes_normalised`** [L65-67]: `def test_backslashes_normalised(self)`
- **test `PathTests.test_manifest_with_traversal_rejected`** [L69-74]: `def test_manifest_with_traversal_rejected(self)`
- **class `VersionAndUrlTests(unittest.TestCase)`** [L77-100]
- **test `VersionAndUrlTests.test_compare`** [L78-83]: `def test_compare(self)`
- **test `VersionAndUrlTests.test_allowed_hosts`** [L85-94]: `def test_allowed_hosts(self)`
- **test `VersionAndUrlTests.test_urls_use_repo_constant`** [L96-100]: `def test_urls_use_repo_constant(self)`

