# `tests/account/test_openai_auth.py`

- Source: [tests/account/test_openai_auth.py](../../../../../tests/account/test_openai_auth.py)
- Kind: python
- Lines: 482

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.account.openai_auth import DYNAMIC_CLIENT_ID, OpenAIAccount, OpenAISignInError, OpenAISignedOut, PLAN_SCOPE, SCOPES, TOKEN_ENDPOINT, REVOKE_ENDPOINT` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 9, via unique basename)
- `from scholarly_translation.account.openai_auth import DpapiAccountStore` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 141, via unique basename) (inside a function)
- `from scholarly_translation.account import openai_auth` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 476, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `base64` (lines 1)
- `hashlib` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 140)
- `sys` (lines 474)
- `tempfile` (lines 139)
- `threading` (lines 4)
- `unittest` (lines 5, 6, 475)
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

- `REDIRECT`
- `SECRETS`

## Classes and functions

- **class `FakeStore`** [L24-38]
- **method `FakeStore.__init__`** [L25-28]: `def __init__(self)`
- **method `FakeStore.load`** [L30-31]: `def load(self)`
- **method `FakeStore.save`** [L33-35]: `def save(self, record)`
- **method `FakeStore.host_id`** [L37-38]: `def host_id(self)`
- **function `jwt`** [L41-44]: `def jwt(claims)`
- **class `Clock`** [L47-52]
- **method `Clock.__init__`** [L48-49]: `def __init__(self, now=1000000.0)`
- **method `Clock.__call__`** [L51-52]: `def __call__(self)`
- **class `FakeTransport`** [L55-67]
- **method `FakeTransport.__init__`** [L56-58]: `def __init__(self)`
- **method `FakeTransport.__call__`** [L60-67]: `def __call__(self, method, url, form=None)`
- **function `query_of`** [L70-71]: `def query_of(url)`
- **class `Base(unittest.TestCase)`** [L74-95]
- **method `Base.setUp`** [L75-79]: `def setUp(self)`
- **method `Base.token_response`** [L81-88]: `def token_response(self, pending, scope=SCOPES, client_id='oaiapp_issued', access='ACCESS-SECRET-1', refresh='REFRESH-SECRET-1', **claim_overrides)`
- **method `Base.sign_in`** [L90-95]: `def sign_in(self, **kw)`
- **class `AuthorizeUrlTests(Base)`** [L98-145]
- **test `AuthorizeUrlTests.test_first_authorize_url_uses_dynamic_client`** [L99-116]: `def test_first_authorize_url_uses_dynamic_client(self)`
- **test `AuthorizeUrlTests.test_saved_client_id_used_later_without_name_hint`** [L118-124]: `def test_saved_client_id_used_later_without_name_hint(self)`
- **test `AuthorizeUrlTests.test_state_and_nonce_are_fresh`** [L126-131]: `def test_state_and_nonce_are_fresh(self)`
- **test `AuthorizeUrlTests.test_host_id_is_reused`** [L133-136]: `def test_host_id_is_reused(self)`
- **test `AuthorizeUrlTests.test_dpapi_host_id_persisted`** [L138-145]: `def test_dpapi_host_id_persisted(self)`
- **class `CallbackTests(Base)`** [L148-204]
- **test `CallbackTests.test_state_mismatch_rejected_without_exchange`** [L149-156]: `def test_state_mismatch_rejected_without_exchange(self)`
- **test `CallbackTests.test_access_denied_stops`** [L158-164]: `def test_access_denied_stops(self)`
- **test `CallbackTests.test_state_checked_before_error`** [L166-170]: `def test_state_checked_before_error(self)`
- **test `CallbackTests.test_missing_code`** [L172-176]: `def test_missing_code(self)`
- **test `CallbackTests.test_different_client_id_rejected_on_reauthorization`** [L178-184]: `def test_different_client_id_rejected_on_reauthorization(self)`
- **test `CallbackTests.test_client_id_may_be_omitted_on_reauthorization`** [L186-191]: `def test_client_id_may_be_omitted_on_reauthorization(self)`
- **test `CallbackTests.test_first_sign_in_requires_issued_client_id`** [L193-197]: `def test_first_sign_in_requires_issued_client_id(self)`
- **test `CallbackTests.test_query_string_accepted`** [L199-204]: `def test_query_string_accepted(self)`
- **class `ExchangeTests(Base)`** [L207-262]
- **test `ExchangeTests.test_exchange_form_and_status`** [L208-222]: `def test_exchange_form_and_status(self)`
- **test `ExchangeTests.test_plan_usage_false_without_direct_scope`** [L224-228]: `def test_plan_usage_false_without_direct_scope(self)`
- **test `ExchangeTests.test_claim_validation`** [L230-246]: `def test_claim_validation(self)`
- **test `ExchangeTests.test_missing_nonce_rejected`** [L248-253]: `def test_missing_nonce_rejected(self)`
- **test `ExchangeTests.test_invalid_grant_on_exchange`** [L255-262]: `def test_invalid_grant_on_exchange(self)`
- **class `RefreshTests(Base)`** [L265-399]
- **method `RefreshTests.refresh_ok`** [L266-269]: `def refresh_ok(self, access='ACCESS-SECRET-2', refresh='REFRESH-SECRET-2', **extra)`
- **test `RefreshTests.test_cached_access_token_used_until_expiry`** [L271-277]: `def test_cached_access_token_used_until_expiry(self)`
- **test `RefreshTests.test_refresh_rotation_persisted_immediately`** [L279-295]: `def test_refresh_rotation_persisted_immediately(self)`
- **test `RefreshTests.test_rotated_token_survives_a_failed_save`** [L297-315]: `def test_rotated_token_survives_a_failed_save(self)`
- **test `RefreshTests.test_unsaved_token_never_overwrites_a_later_sign_in_or_sign_out`** [L317-332]: `def test_unsaved_token_never_overwrites_a_later_sign_in_or_sign_out(self)`
- **test `RefreshTests.test_refresh_updates_scope`** [L334-339]: `def test_refresh_updates_scope(self)`
- **test `RefreshTests.test_terminal_refresh_errors_sign_out_but_keep_client_id`** [L341-355]: `def test_terminal_refresh_errors_sign_out_but_keep_client_id(self)`
- **test `RefreshTests.test_nested_error_object_is_understood`** [L357-362]: `def test_nested_error_object_is_understood(self)`
- **test `RefreshTests.test_temporary_failures_keep_credentials`** [L364-372]: `def test_temporary_failures_keep_credentials(self)`
- **test `RefreshTests.test_signed_out_raises`** [L374-376]: `def test_signed_out_raises(self)`
- **test `RefreshTests.test_concurrent_refresh_is_serialized`** [L378-399]: `def test_concurrent_refresh_is_serialized(self)`
- **class `SignOutTests(Base)`** [L402-428]
- **test `SignOutTests.test_sign_out_revokes_and_keeps_host_and_client_id`** [L403-418]: `def test_sign_out_revokes_and_keeps_host_and_client_id(self)`
- **test `SignOutTests.test_sign_out_survives_revoke_failure`** [L420-424]: `def test_sign_out_survives_revoke_failure(self)`
- **test `SignOutTests.test_sign_out_when_signed_out_is_harmless`** [L426-428]: `def test_sign_out_when_signed_out_is_harmless(self)`
- **class `NoLeakTests(Base)`** [L431-469]
- **method `NoLeakTests.assertClean`** [L432-434]: `def assertClean(self, text)`
- **test `NoLeakTests.test_reprs_and_errors_do_not_contain_tokens`** [L436-469]: `def test_reprs_and_errors_do_not_contain_tokens(self)`
- **class `DefaultAccountTests(unittest.TestCase)`** [L472-478]
- **test `DefaultAccountTests.test_default_account_is_none_off_windows`** [L473-478]: `def test_default_account_is_none_off_windows(self)`

