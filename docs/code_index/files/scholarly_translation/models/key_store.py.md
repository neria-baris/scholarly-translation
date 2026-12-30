# `scholarly_translation/models/key_store.py`

- Source: [scholarly_translation/models/key_store.py](../../../../../scholarly_translation/models/key_store.py)
- Kind: python
- Lines: 116

## Module docstring

> Opt-in persistent storage for provider API keys.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 9)
- `ctypes` (lines 25, 26)
- `sys` (lines 11)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/account/google_auth.py](../account/google_auth.py.md) (line 324, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 240, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 1304, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1264, import)
- [tests/models/test_key_store.py](../../tests/models/test_key_store.py.md) (line 21, import)

## Top-level constants

- `TARGET_PREFIX`
- `_MAX_BLOB_BYTES`

## Classes and functions

- **class `KeyStoreError(OSError)`** [L17-18]
- **class `WindowsCredentialStore`** [L21-106] - Generic credentials named ``ScholarlyTranslation/provider/<provider_id>``.
- **method `WindowsCredentialStore.__init__`** [L24-58]: `def __init__(self, prefix: str = TARGET_PREFIX)`
- **method `WindowsCredentialStore._error`** [L60-62]: `def _error(self, action: str) -> KeyStoreError`
- **method `WindowsCredentialStore.load_all`** [L64-85]: `def load_all(self) -> dict[str, str]`
- **method `WindowsCredentialStore.save`** [L87-102]: `def save(self, provider_id: str, key: str) -> None`
- **method `WindowsCredentialStore.delete`** [L104-106]: `def delete(self, provider_id: str) -> None`
- **function `default_key_store`** [L109-116]: `def default_key_store()` - The platform store, or None where persistent keys are not supported.

