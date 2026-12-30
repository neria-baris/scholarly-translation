# `tests/account/test_openai_auth.py`

- Source: [tests/account/test_openai_auth.py](../../../../../tests/account/test_openai_auth.py)
- Kind: python
- Lines: 444

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.account.openai_auth import DYNAMIC_CLIENT_ID, OpenAIAccount, OpenAISignInError, OpenAISignedOut, PLAN_SCOPE, SCOPES, TOKEN_ENDPOINT, REVOKE_ENDPOINT` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 8, via unique basename)
- `from scholarly_translation.account.openai_auth import DpapiAccountStore` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 140, via unique basename) (inside a function)
- `from scholarly_translation.account import openai_auth` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 438, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `base64` (lines 1)
- `hashlib` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 139)
- `sys` (lines 436)
- `tempfile` (lines 138)
- `threading` (lines 4)
- `unittest` (lines 5, 437)
- `urllib` (lines 6)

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

- `REDIRECT`
- `SECRETS`

## Classes and functions

- **class `FakeStore`** [L23-37]
- **method `FakeStore.__init__`** [L24-27]: `def __init__(self)`
- **method `FakeStore.load`** [L29-30]: `def load(self)`
- **method `FakeStore.save`** [L32-34]: `def save(self, record)`
- **method `FakeStore.host_id`** [L36-37]: `def host_id(self)`
- **function `jwt`** [L40-43]: `def jwt(claims)`
- **class `Clock`** [L46-51]
- **method `Clock.__init__`** [L47-48]: `def __init__(self, now=1000000.0)`
- **method `Clock.__call__`** [L50-51]: `def __call__(self)`
- **class `FakeTransport`** [L54-66]
- **method `FakeTransport.__init__`** [L55-57]: `def __init__(self)`
- **method `FakeTransport.__call__`** [L59-66]: `def __call__(self, method, url, form=None)`
- **function `query_of`** [L69-70]: `def query_of(url)`
- **class `Base(unittest.TestCase)`** [L73-94]
- **method `Base.setUp`** [L74-78]: `def setUp(self)`
- **method `Base.token_response`** [L80-87]: `def token_response(self, pending, scope=SCOPES, client_id='oaiapp_issued', access='ACCESS-SECRET-1', refresh='REFRESH-SECRET-1', **claim_overrides)`
- **method `Base.sign_in`** [L89-94]: `def sign_in(self, **kw)`
- **class `AuthorizeUrlTests(Base)`** [L97-144]
- **test `AuthorizeUrlTests.test_first_authorize_url_uses_dynamic_client`** [L98-115]: `def test_first_authorize_url_uses_dynamic_client(self)`
- **test `AuthorizeUrlTests.test_saved_client_id_used_later_without_name_hint`** [L117-123]: `def test_saved_client_id_used_later_without_name_hint(self)`
- **test `AuthorizeUrlTests.test_state_and_nonce_are_fresh`** [L125-130]: `def test_state_and_nonce_are_fresh(self)`
- **test `AuthorizeUrlTests.test_host_id_is_reused`** [L132-135]: `def test_host_id_is_reused(self)`
- **test `AuthorizeUrlTests.test_dpapi_host_id_persisted`** [L137-144]: `def test_dpapi_host_id_persisted(self)`
- **class `CallbackTests(Base)`** [L147-203]
- **test `CallbackTests.test_state_mismatch_rejected_without_exchange`** [L148-155]: `def test_state_mismatch_rejected_without_exchange(self)`
- **test `CallbackTests.test_access_denied_stops`** [L157-163]: `def test_access_denied_stops(self)`
- **test `CallbackTests.test_state_checked_before_error`** [L165-169]: `def test_state_checked_before_error(self)`
- **test `CallbackTests.test_missing_code`** [L171-175]: `def test_missing_code(self)`
- **test `CallbackTests.test_different_client_id_rejected_on_reauthorization`** [L177-183]: `def test_different_client_id_rejected_on_reauthorization(self)`
- **test `CallbackTests.test_client_id_may_be_omitted_on_reauthorization`** [L185-190]: `def test_client_id_may_be_omitted_on_reauthorization(self)`
- **test `CallbackTests.test_first_sign_in_requires_issued_client_id`** [L192-196]: `def test_first_sign_in_requires_issued_client_id(self)`
- **test `CallbackTests.test_query_string_accepted`** [L198-203]: `def test_query_string_accepted(self)`
- **class `ExchangeTests(Base)`** [L206-261]
- **test `ExchangeTests.test_exchange_form_and_status`** [L207-221]: `def test_exchange_form_and_status(self)`
- **test `ExchangeTests.test_plan_usage_false_without_direct_scope`** [L223-227]: `def test_plan_usage_false_without_direct_scope(self)`
- **test `ExchangeTests.test_claim_validation`** [L229-245]: `def test_claim_validation(self)`
- **test `ExchangeTests.test_missing_nonce_rejected`** [L247-252]: `def test_missing_nonce_rejected(self)`
- **test `ExchangeTests.test_invalid_grant_on_exchange`** [L254-261]: `def test_invalid_grant_on_exchange(self)`
- **class `RefreshTests(Base)`** [L264-361]
- **method `RefreshTests.refresh_ok`** [L265-268]: `def refresh_ok(self, access='ACCESS-SECRET-2', refresh='REFRESH-SECRET-2', **extra)`
- **test `RefreshTests.test_cached_access_token_used_until_expiry`** [L270-276]: `def test_cached_access_token_used_until_expiry(self)`
- **test `RefreshTests.test_refresh_rotation_persisted_immediately`** [L278-294]: `def test_refresh_rotation_persisted_immediately(self)`
- **test `RefreshTests.test_refresh_updates_scope`** [L296-301]: `def test_refresh_updates_scope(self)`
- **test `RefreshTests.test_terminal_refresh_errors_sign_out_but_keep_client_id`** [L303-317]: `def test_terminal_refresh_errors_sign_out_but_keep_client_id(self)`
- **test `RefreshTests.test_nested_error_object_is_understood`** [L319-324]: `def test_nested_error_object_is_understood(self)`
- **test `RefreshTests.test_temporary_failures_keep_credentials`** [L326-334]: `def test_temporary_failures_keep_credentials(self)`
- **test `RefreshTests.test_signed_out_raises`** [L336-338]: `def test_signed_out_raises(self)`
- **test `RefreshTests.test_concurrent_refresh_is_serialized`** [L340-361]: `def test_concurrent_refresh_is_serialized(self)`
- **class `SignOutTests(Base)`** [L364-390]
- **test `SignOutTests.test_sign_out_revokes_and_keeps_host_and_client_id`** [L365-380]: `def test_sign_out_revokes_and_keeps_host_and_client_id(self)`
- **test `SignOutTests.test_sign_out_survives_revoke_failure`** [L382-386]: `def test_sign_out_survives_revoke_failure(self)`
- **test `SignOutTests.test_sign_out_when_signed_out_is_harmless`** [L388-390]: `def test_sign_out_when_signed_out_is_harmless(self)`
- **class `NoLeakTests(Base)`** [L393-431]
- **method `NoLeakTests.assertClean`** [L394-396]: `def assertClean(self, text)`
- **test `NoLeakTests.test_reprs_and_errors_do_not_contain_tokens`** [L398-431]: `def test_reprs_and_errors_do_not_contain_tokens(self)`
- **class `DefaultAccountTests(unittest.TestCase)`** [L434-440]
- **test `DefaultAccountTests.test_default_account_is_none_off_windows`** [L435-440]: `def test_default_account_is_none_off_windows(self)`

