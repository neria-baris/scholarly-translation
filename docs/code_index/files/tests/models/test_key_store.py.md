# `tests/models/test_key_store.py`

- Source: [tests/models/test_key_store.py](../../../../../tests/models/test_key_store.py)
- Kind: python
- Lines: 185

## Module docstring

> Opt-in persistent API keys ("remember on this computer").

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 20, via unique basename)
- `from scholarly_translation.models.key_store import WindowsCredentialStore` -> [scholarly_translation/models/key_store.py](../../scholarly_translation/models/key_store.py.md) (line 21, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 14)
- `json` (lines 7)
- `os` (lines 8)
- `pathlib` (lines 15)
- `secrets` (lines 9)
- `sys` (lines 10)
- `tempfile` (lines 11)
- `threading` (lines 12)
- `unittest` (lines 13, 16)
- `urllib` (lines 17, 18)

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

- none

## Classes and functions

- **class `MemoryStore`** [L24-35]
- **method `MemoryStore.__init__`** [L25-26]: `def __init__(self, initial=None)`
- **method `MemoryStore.load_all`** [L28-29]: `def load_all(self)`
- **method `MemoryStore.save`** [L31-32]: `def save(self, provider_id, key)`
- **method `MemoryStore.delete`** [L34-35]: `def delete(self, provider_id)`
- **class `FailingStore(MemoryStore)`** [L38-43]
- **method `FailingStore.load_all`** [L39-40]: `def load_all(self)`
- **method `FailingStore.save`** [L42-43]: `def save(self, provider_id, key)`
- **class `RememberKeysHTTPTests(unittest.TestCase)`** [L46-165]
- **method `RememberKeysHTTPTests.start`** [L47-54]: `def start(self, store)`
- **method `RememberKeysHTTPTests.setUp`** [L56-64]: `def setUp(self)`
- **method `RememberKeysHTTPTests.post`** [L66-71]: `def post(self, route, payload)`
- **test `RememberKeysHTTPTests.test_saved_key_is_available_after_restart_and_never_echoed`** [L73-81]: `def test_saved_key_is_available_after_restart_and_never_echoed(self)`
- **test `RememberKeysHTTPTests.test_remember_saves_and_plain_save_does_not`** [L83-95]: `def test_remember_saves_and_plain_save_does_not(self)`
- **test `RememberKeysHTTPTests.test_replacing_without_remember_removes_the_stale_saved_key`** [L97-103]: `def test_replacing_without_remember_removes_the_stale_saved_key(self)`
- **test `RememberKeysHTTPTests.test_clearing_a_key_deletes_it_from_the_store`** [L105-110]: `def test_clearing_a_key_deletes_it_from_the_store(self)`
- **test `RememberKeysHTTPTests.test_forget_saved_keeps_the_key_for_this_run`** [L112-119]: `def test_forget_saved_keeps_the_key_for_this_run(self)`
- **test `RememberKeysHTTPTests.test_without_a_store_remember_is_unsupported_and_memory_only`** [L121-128]: `def test_without_a_store_remember_is_unsupported_and_memory_only(self)`
- **test `RememberKeysHTTPTests.test_invalid_remember_value_is_rejected`** [L130-136]: `def test_invalid_remember_value_is_rejected(self)`
- **test `RememberKeysHTTPTests.test_store_failures_do_not_break_the_server_or_keep_a_half_saved_key`** [L138-147]: `def test_store_failures_do_not_break_the_server_or_keep_a_half_saved_key(self)`
- **test `RememberKeysHTTPTests.test_keys_from_the_environment_are_reported_as_external`** [L149-159]: `def test_keys_from_the_environment_are_reported_as_external(self)`
- **test `RememberKeysHTTPTests.test_invalid_stored_entries_are_ignored`** [L161-165]: `def test_invalid_stored_entries_are_ignored(self)`
- **class `WindowsCredentialStoreTests(unittest.TestCase)`** [L169-181] decorators: @unittest.skipUnless(sys.platform == 'win32', 'Windows Credential Manager only')
- **test `WindowsCredentialStoreTests.test_round_trip_with_a_test_only_prefix`** [L170-181]: `def test_round_trip_with_a_test_only_prefix(self)`

