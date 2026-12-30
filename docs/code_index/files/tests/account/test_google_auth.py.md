# `tests/account/test_google_auth.py`

- Source: [tests/account/test_google_auth.py](../../../../../tests/account/test_google_auth.py)
- Kind: python
- Lines: 275

## Module docstring

> Offline tests for Google sign-in (injected transport, store and clock).

## Imports

### Internal (repo files)

- `from scholarly_translation.account.google_auth import Account, AccountConfigError, GOOGLE_TARGET_PREFIX, GoogleAccount, GoogleClientConfig, REVOKE_ENDPOINT, SCOPES, SignInError, SignedOut, TOKEN_ENDPOINT` -> [scholarly_translation/account/google_auth.py](../../scholarly_translation/account/google_auth.py.md) (line 10, via unique basename)

### External (third-party)

- none

### Standard library

- `base64` (lines 2)
- `hashlib` (lines 3)
- `json` (lines 4)
- `pathlib` (lines 8)
- `tempfile` (lines 5)
- `unittest` (lines 6)
- `urllib` (lines 7)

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

- `ACCESS`
- `CLIENT_ID`
- `NOW`
- `REFRESH`
- `SECRET`

## Classes and functions

- **function `jwt`** [L22-27]: `def jwt(**overrides)`
- **class `FakeStore`** [L30-43]
- **method `FakeStore.__init__`** [L31-33]: `def __init__(self)`
- **method `FakeStore.load_all`** [L35-36]: `def load_all(self)`
- **method `FakeStore.save`** [L38-39]: `def save(self, key, value)`
- **method `FakeStore.delete`** [L41-43]: `def delete(self, key)`
- **class `FakeTransport`** [L46-53]
- **method `FakeTransport.__init__`** [L47-49]: `def __init__(self, *responses)`
- **method `FakeTransport.__call__`** [L51-53]: `def __call__(self, method, url, form=None)`
- **function `ok_exchange`** [L56-58]: `def ok_exchange(**claim_overrides)`
- **class `Clock`** [L61-66]
- **method `Clock.__init__`** [L62-63]: `def __init__(self)`
- **method `Clock.__call__`** [L65-66]: `def __call__(self)`
- **function `make`** [L69-74]: `def make(*responses, store=None)`
- **function `callback`** [L77-80]: `def callback(pending, **extra)`
- **class `BeginTests(unittest.TestCase)`** [L83-110]
- **test `BeginTests.test_url_has_pkce_state_scopes_and_consent`** [L84-98]: `def test_url_has_pkce_state_scopes_and_consent(self)`
- **test `BeginTests.test_no_consent_prompt_when_refresh_token_stored`** [L100-105]: `def test_no_consent_prompt_when_refresh_token_stored(self)`
- **test `BeginTests.test_state_is_random`** [L107-110]: `def test_state_is_random(self)`
- **class `CompleteTests(unittest.TestCase)`** [L113-175]
- **method `CompleteTests.fail_reason`** [L114-119]: `def fail_reason(self, auth, pending, query)`
- **test `CompleteTests.test_state_mismatch_and_missing`** [L121-126]: `def test_state_mismatch_and_missing(self)`
- **test `CompleteTests.test_error_callback`** [L128-132]: `def test_error_callback(self)`
- **test `CompleteTests.test_missing_code`** [L134-137]: `def test_missing_code(self)`
- **test `CompleteTests.test_bad_claims`** [L139-147]: `def test_bad_claims(self)`
- **test `CompleteTests.test_alternate_issuer_accepted`** [L149-152]: `def test_alternate_issuer_accepted(self)`
- **test `CompleteTests.test_token_endpoint_failure_does_not_leak`** [L154-157]: `def test_token_endpoint_failure_does_not_leak(self)`
- **test `CompleteTests.test_success_stores_refresh_under_sub`** [L159-170]: `def test_success_stores_refresh_under_sub(self)`
- **test `CompleteTests.test_query_string_accepted`** [L172-175]: `def test_query_string_accepted(self)`
- **class `TokenTests(unittest.TestCase)`** [L178-247]
- **method `TokenTests.signed_in`** [L179-183]: `def signed_in(self, *more)`
- **test `TokenTests.test_refresh_when_expired`** [L185-192]: `def test_refresh_when_expired(self)`
- **test `TokenTests.test_invalidate_forces_refresh_before_expiry`** [L194-199]: `def test_invalidate_forces_refresh_before_expiry(self)`
- **test `TokenTests.test_invalid_grant_signs_out_once`** [L201-211]: `def test_invalid_grant_signs_out_once(self)`
- **test `TokenTests.test_transient_failure_keeps_session`** [L213-220]: `def test_transient_failure_keeps_session(self)`
- **test `TokenTests.test_signed_out_state`** [L222-225]: `def test_signed_out_state(self)`
- **test `TokenTests.test_restore_from_store`** [L227-232]: `def test_restore_from_store(self)`
- **test `TokenTests.test_sign_out_revokes_and_deletes`** [L234-239]: `def test_sign_out_revokes_and_deletes(self)`
- **test `TokenTests.test_sign_out_survives_revoke_failure`** [L241-247]: `def test_sign_out_survives_revoke_failure(self)`
- **class `ConfigTests(unittest.TestCase)`** [L250-271]
- **test `ConfigTests.test_env_and_repr`** [L251-255]: `def test_env_and_repr(self)`
- **test `ConfigTests.test_missing_config`** [L257-259]: `def test_missing_config(self)`
- **test `ConfigTests.test_json_config_reads_desktop_client_secret`** [L261-271]: `def test_json_config_reads_desktop_client_secret(self)`

