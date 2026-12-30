# `tests/ui/test_account_ui.py`

- Source: [tests/ui/test_account_ui.py](../../../../../tests/ui/test_account_ui.py)
- Kind: python
- Lines: 421

## Module docstring

> CLOUD-LIBRARY C3: account routes, background Drive sync and the account UI.

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 21, via unique basename)
- `from scholarly_translation.account.drive_library import DriveNetworkError, DriveQuotaError, RemoteBook, SyncConflict` -> [scholarly_translation/account/drive_library.py](../../scholarly_translation/account/drive_library.py.md) (line 22, via unique basename)
- `from scholarly_translation.account.google_auth import Account, PendingSignIn, SignedOut, SignInError` -> [scholarly_translation/account/google_auth.py](../../scholarly_translation/account/google_auth.py.md) (line 25, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 26, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 27, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 15)
- `json` (lines 6)
- `os` (lines 7)
- `pathlib` (lines 16)
- `re` (lines 8)
- `subprocess` (lines 9)
- `sys` (lines 10)
- `tempfile` (lines 11)
- `threading` (lines 12)
- `time` (lines 13)
- `unittest` (lines 14, 17)
- `urllib` (lines 18, 19)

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

- `ROOT`
- `SECRET_MARKERS`
- `TOKEN`
- `UI_DIR`

## Classes and functions

- **class `FakeAccount`** [L35-71]
- **method `FakeAccount.__init__`** [L36-40]: `def __init__(self, signed_in=False, email='reader@example.com', name='Reader One')`
- **method `FakeAccount.signed_in`** [L43-44]: `def signed_in(self)` decorators: @property
- **method `FakeAccount.account`** [L47-48]: `def account(self)` decorators: @property
- **method `FakeAccount.restore`** [L50-51]: `def restore(self)`
- **method `FakeAccount.begin_sign_in`** [L53-55]: `def begin_sign_in(self, redirect_uri)`
- **method `FakeAccount.complete_sign_in`** [L57-61]: `def complete_sign_in(self, pending, query)`
- **method `FakeAccount.sign_out`** [L63-65]: `def sign_out(self)`
- **method `FakeAccount.access_token`** [L67-68]: `def access_token(self)`
- **method `FakeAccount.invalidate_access_token`** [L70-71]: `def invalidate_access_token(self)`
- **class `FakeDrive`** [L74-95]
- **method `FakeDrive.__init__`** [L75-80]: `def __init__(self)`
- **method `FakeDrive.sync_pending`** [L82-86]: `def sync_pending(self)`
- **method `FakeDrive.list_remote`** [L88-89]: `def list_remote(self)`
- **method `FakeDrive.download`** [L91-95]: `def download(self, job_id)`
- **class `AccountServerCase(unittest.TestCase)`** [L98-149]
- **method `AccountServerCase.setUp`** [L101-109]: `def setUp(self)`
- **method `AccountServerCase.start_server`** [L111-117]: `def start_server(self, account_factory)`
- **method `AccountServerCase.stop_server`** [L119-122]: `def stop_server(self)`
- **method `AccountServerCase.post`** [L124-133]: `def post(self, route, payload=None, token=TOKEN, origin='same')`
- **method `AccountServerCase.get`** [L135-140]: `def get(self, path)`
- **method `AccountServerCase.wait_sync`** [L142-149]: `def wait_sync(self, predicate, timeout=5)`
- **class `UnavailableTests(AccountServerCase)`** [L152-167]
- **method `UnavailableTests.setUp`** [L153-160]: `def setUp(self)`
- **test `UnavailableTests.test_account_unavailable_when_factory_returns_none`** [L162-167]: `def test_account_unavailable_when_factory_returns_none(self)`
- **class `SignedOutTests(AccountServerCase)`** [L170-231]
- **test `SignedOutTests.test_account_reports_signed_out`** [L171-176]: `def test_account_reports_signed_out(self)`
- **test `SignedOutTests.test_sign_in_returns_url_and_opens_browser`** [L178-184]: `def test_sign_in_returns_url_and_opens_browser(self)`
- **test `SignedOutTests.test_callback_with_wrong_state_shows_error_and_stays_signed_out`** [L186-196]: `def test_callback_with_wrong_state_shows_error_and_stays_signed_out(self)`
- **test `SignedOutTests.test_callback_without_pending_sign_in_is_an_error_page`** [L198-202]: `def test_callback_without_pending_sign_in_is_an_error_page(self)`
- **test `SignedOutTests.test_callback_success_signs_in_escapes_values_and_starts_sync`** [L204-217]: `def test_callback_success_signs_in_escapes_values_and_starts_sync(self)`
- **test `SignedOutTests.test_pending_sign_in_expires`** [L219-224]: `def test_pending_sign_in_expires(self)`
- **test `SignedOutTests.test_sync_remote_and_restore_need_sign_in`** [L226-231]: `def test_sync_remote_and_restore_need_sign_in(self)`
- **class `SignedInTests(AccountServerCase)`** [L234-342]
- **test `SignedInTests.test_account_reports_identity_without_secrets`** [L237-244]: `def test_account_reports_identity_without_secrets(self)`
- **test `SignedInTests.test_sign_out`** [L246-252]: `def test_sign_out(self)`
- **test `SignedInTests.test_new_post_routes_enforce_token_and_origin`** [L254-262]: `def test_new_post_routes_enforce_token_and_origin(self)`
- **test `SignedInTests.test_sync_now_runs_fake_sync_once_and_reports_summary`** [L264-272]: `def test_sync_now_runs_fake_sync_once_and_reports_summary(self)`
- **test `SignedInTests.test_signed_out_during_sync_sets_signed_out_state`** [L274-279]: `def test_signed_out_during_sync_sets_signed_out_state(self)`
- **test `SignedInTests.test_sync_failures_are_reported_as_safe_codes`** [L281-288]: `def test_sync_failures_are_reported_as_safe_codes(self)`
- **test `SignedInTests.test_remote_library_lists_books`** [L290-297]: `def test_remote_library_lists_books(self)`
- **test `SignedInTests.test_remote_library_error_is_safe`** [L299-303]: `def test_remote_library_error_is_safe(self)`
- **test `SignedInTests.test_restore_success`** [L305-308]: `def test_restore_success(self)`
- **test `SignedInTests.test_restore_conflict_is_409`** [L310-313]: `def test_restore_conflict_is_409(self)`
- **test `SignedInTests.test_restore_rejects_unsafe_ids`** [L315-320]: `def test_restore_rejects_unsafe_ids(self)`
- **test `SignedInTests.test_completed_job_triggers_background_sync`** [L322-342]: `def test_completed_job_triggers_background_sync(self)`
- **class `OutputRootTests(unittest.TestCase)`** [L345-363]
- **test `OutputRootTests.test_output_root_derives_from_data_root`** [L346-355]: `def test_output_root_derives_from_data_root(self)`
- **test `OutputRootTests.test_artifact_checks_accept_data_root_and_dev_outputs`** [L357-363]: `def test_artifact_checks_accept_data_root_and_dev_outputs(self)`
- **class `StaticAccountUiTests(unittest.TestCase)`** [L366-417]
- **method `StaticAccountUiTests.setUpClass`** [L368-373]: `def setUpClass(cls)` decorators: @classmethod
- **test `StaticAccountUiTests.test_account_area_is_hidden_until_the_server_says_available`** [L375-376]: `def test_account_area_is_hidden_until_the_server_says_available(self)`
- **test `StaticAccountUiTests.test_sign_in_button_and_menu_exist_with_i18n`** [L378-385]: `def test_sign_in_button_and_menu_exist_with_i18n(self)`
- **test `StaticAccountUiTests.test_english_keys_exist`** [L387-390]: `def test_english_keys_exist(self)`
- **test `StaticAccountUiTests.test_library_restore_and_badge_text_exist`** [L392-399]: `def test_library_restore_and_badge_text_exist(self)`
- **test `StaticAccountUiTests.test_routes_used_by_the_ui`** [L401-403]: `def test_routes_used_by_the_ui(self)`
- **test `StaticAccountUiTests.test_menu_is_keyboard_accessible`** [L405-409]: `def test_menu_is_keyboard_accessible(self)`
- **test `StaticAccountUiTests.test_sync_status_strings_are_localised`** [L411-413]: `def test_sync_status_strings_are_localised(self)`
- **test `StaticAccountUiTests.test_no_secrets_or_external_urls_in_ui_files`** [L415-417]: `def test_no_secrets_or_external_urls_in_ui_files(self)`

