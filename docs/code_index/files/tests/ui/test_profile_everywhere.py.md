# `tests/ui/test_profile_everywhere.py`

- Source: [tests/ui/test_profile_everywhere.py](../../../../../tests/ui/test_profile_everywhere.py)
- Kind: python
- Lines: 111

## Module docstring

> PROFILE-EVERYWHERE: a drawn profile button and a sign-in window on every page.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 12, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 8)
- `pathlib` (lines 9)
- `re` (lines 5)
- `threading` (lines 6)
- `unittest` (lines 7)
- `urllib` (lines 10)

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

- `HELP_PAGES`
- `PAGES`
- `ROOT`
- `TOKEN`
- `UI_DIR`

## Classes and functions

- **class `ProfileEverywhereTests(unittest.TestCase)`** [L21-107]
- **method `ProfileEverywhereTests.setUpClass`** [L23-26]: `def setUpClass(cls)` decorators: @classmethod
- **method `ProfileEverywhereTests.tearDownClass`** [L29-31]: `def tearDownClass(cls)` decorators: @classmethod
- **method `ProfileEverywhereTests.get`** [L33-35]: `def get(self, path)`
- **test `ProfileEverywhereTests.test_every_page_has_the_mount_and_loads_the_assets`** [L37-46]: `def test_every_page_has_the_mount_and_loads_the_assets(self)`
- **test `ProfileEverywhereTests.test_the_token_config_is_injected_before_the_script`** [L48-56]: `def test_the_token_config_is_injected_before_the_script(self)`
- **test `ProfileEverywhereTests.test_static_files_are_served`** [L58-66]: `def test_static_files_are_served(self)`
- **test `ProfileEverywhereTests.test_old_google_header_button_is_hidden_but_drive_actions_stay_reachable`** [L68-78]: `def test_old_google_header_button_is_hidden_but_drive_actions_stay_reachable(self)`
- **test `ProfileEverywhereTests.test_window_uses_only_existing_routes`** [L80-86]: `def test_window_uses_only_existing_routes(self)`
- **test `ProfileEverywhereTests.test_drawing_is_flat_and_accessible`** [L88-97]: `def test_drawing_is_flat_and_accessible(self)`
- **test `ProfileEverywhereTests.test_no_secret_text_in_pages_or_assets`** [L99-107]: `def test_no_secret_text_in_pages_or_assets(self)`

