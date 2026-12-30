# `tests/ui/test_update_ui.py`

- Source: [tests/ui/test_update_ui.py](../../../../../tests/ui/test_update_ui.py)
- Kind: python
- Lines: 133

## Module docstring

> CLOUD-LIBRARY C6 integration in the web UI: update status route, the
> automatic-update setting and the quiet notices. Offline; ui_status is patched.

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 13, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 14, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 15, via unique basename)
- `from scholarly_translation.update import updater` -> [scholarly_translation/update/updater.py](../../scholarly_translation/update/updater.py.md) (line 98, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `http` (lines 7)
- `json` (lines 3)
- `pathlib` (lines 8)
- `tempfile` (lines 4)
- `threading` (lines 5)
- `unittest` (lines 6, 9)
- `urllib` (lines 10, 11)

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

- `STATUS`
- `TOKEN`
- `UI_DIR`

## Classes and functions

- **class `UpdateRouteTests(unittest.TestCase)`** [L24-99]
- **method `UpdateRouteTests.setUp`** [L25-35]: `def setUp(self)`
- **method `UpdateRouteTests.stop`** [L37-40]: `def stop(self)`
- **method `UpdateRouteTests.post`** [L42-50]: `def post(self, route, payload=None, token=TOKEN)`
- **test `UpdateRouteTests.test_status_is_null_in_a_development_checkout`** [L52-54]: `def test_status_is_null_in_a_development_checkout(self)`
- **test `UpdateRouteTests.test_real_ui_status_is_none_outside_an_installation`** [L56-59]: `def test_real_ui_status_is_none_outside_an_installation(self)`
- **test `UpdateRouteTests.test_status_is_passed_through_when_installed`** [L61-66]: `def test_status_is_passed_through_when_installed(self)`
- **test `UpdateRouteTests.test_settings_validate_bool_and_apply`** [L68-81]: `def test_settings_validate_bool_and_apply(self)`
- **test `UpdateRouteTests.test_settings_unavailable_in_a_development_checkout`** [L83-89]: `def test_settings_unavailable_in_a_development_checkout(self)`
- **test `UpdateRouteTests.test_token_is_required`** [L91-93]: `def test_token_is_required(self)`
- **test `UpdateRouteTests.test_set_auto_update_writes_to_the_data_root`** [L95-99]: `def test_set_auto_update_writes_to_the_data_root(self)`
- **class `StaticUpdateUiTests(unittest.TestCase)`** [L102-129]
- **method `StaticUpdateUiTests.setUpClass`** [L104-107]: `def setUpClass(cls)` decorators: @classmethod
- **test `StaticUpdateUiTests.test_everything_is_hidden_by_default`** [L109-112]: `def test_everything_is_hidden_by_default(self)`
- **test `StaticUpdateUiTests.test_auto_update_checkbox_has_a_localised_label`** [L114-117]: `def test_auto_update_checkbox_has_a_localised_label(self)`
- **test `StaticUpdateUiTests.test_notice_is_dismissible_and_remembered_safely`** [L119-125]: `def test_notice_is_dismissible_and_remembered_safely(self)`
- **test `StaticUpdateUiTests.test_ui_uses_the_new_routes`** [L127-129]: `def test_ui_uses_the_new_routes(self)`

