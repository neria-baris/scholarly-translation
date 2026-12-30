# `tests/ui/test_ui_redesign.py`

- Source: [tests/ui/test_ui_redesign.py](../../../../../tests/ui/test_ui_redesign.py)
- Kind: python
- Lines: 196

## Module docstring

> UI-LIBRARY-REDESIGN: theme layer, bundled typeface, logo and the library cat (contract
> audit/contracts/ui_library_redesign.md). Static text checks plus a live route check.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 11, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 7)
- `json` (lines 3)
- `pathlib` (lines 8)
- `re` (lines 4)
- `threading` (lines 5)
- `unittest` (lines 6)
- `urllib` (lines 9, 189)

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

- `UI_DIR`

## Classes and functions

- **function `_read`** [L16-17]: `def _read(name)`
- **class `RedesignStaticTests(unittest.TestCase)`** [L20-65]
- **method `RedesignStaticTests.setUpClass`** [L22-27]: `def setUpClass(cls)` decorators: @classmethod
- **test `RedesignStaticTests.test_theme_and_cat_load_after_the_base_styles_and_before_the_app`** [L29-32]: `def test_theme_and_cat_load_after_the_base_styles_and_before_the_app(self)`
- **test `RedesignStaticTests.test_logo_and_tab_icon`** [L34-42]: `def test_logo_and_tab_icon(self)`
- **test `RedesignStaticTests.test_cat_perches_mark_real_surfaces`** [L44-48]: `def test_cat_perches_mark_real_surfaces(self)`
- **test `RedesignStaticTests.test_no_remote_resources`** [L50-54]: `def test_no_remote_resources(self)`
- **test `RedesignStaticTests.test_cat_is_local_and_decorative`** [L56-61]: `def test_cat_is_local_and_decorative(self)`
- **test `RedesignStaticTests.test_app_hooks_are_guarded`** [L63-65]: `def test_app_hooks_are_guarded(self)`
- **class `ShelfTests(unittest.TestCase)`** [L68-100] - Stage 2: the shelf is built from the rendered list items and keeps their handlers.
- **method `ShelfTests.setUpClass`** [L72-76]: `def setUpClass(cls)` decorators: @classmethod
- **test `ShelfTests.test_shelf_loads_between_the_cat_and_the_app`** [L78-82]: `def test_shelf_loads_between_the_cat_and_the_app(self)`
- **test `ShelfTests.test_every_library_render_rebuilds_the_shelf`** [L84-88]: `def test_every_library_render_rebuilds_the_shelf(self)`
- **test `ShelfTests.test_shelf_moves_whole_items_so_their_actions_keep_working`** [L90-94]: `def test_shelf_moves_whole_items_so_their_actions_keep_working(self)`
- **test `ShelfTests.test_books_are_matte`** [L96-100]: `def test_books_are_matte(self)`
- **class `StartScreenTests(unittest.TestCase)`** [L103-127] - Stage 3: grouped options and option cards over the original selects.
- **method `StartScreenTests.setUpClass`** [L107-110]: `def setUpClass(cls)` decorators: @classmethod
- **test `StartScreenTests.test_options_are_grouped_and_every_field_kept`** [L112-119]: `def test_options_are_grouped_and_every_field_kept(self)`
- **test `StartScreenTests.test_cards_write_the_select_and_follow_it`** [L121-127]: `def test_cards_write_the_select_and_follow_it(self)`
- **class `ResultFixTests(unittest.TestCase)`** [L130-135]
- **test `ResultFixTests.test_auto_quality_label_returns_a_value`** [L131-135]: `def test_auto_quality_label_returns_a_value(self)`
- **class `WhatsNewTests(unittest.TestCase)`** [L138-148]
- **test `WhatsNewTests.test_every_version_has_the_same_notes_in_both_languages`** [L139-148]: `def test_every_version_has_the_same_notes_in_both_languages(self)`
- **class `LearningWindowTests(unittest.TestCase)`** [L151-159]
- **test `LearningWindowTests.test_learning_window_shares_the_look_and_the_cat`** [L152-159]: `def test_learning_window_shares_the_look_and_the_cat(self)`
- **class `RedesignRouteTests(unittest.TestCase)`** [L162-192]
- **method `RedesignRouteTests.setUp`** [L163-167]: `def setUp(self)`
- **method `RedesignRouteTests.tearDown`** [L169-171]: `def tearDown(self)`
- **test `RedesignRouteTests.test_new_static_files_are_served`** [L173-179]: `def test_new_static_files_are_served(self)`
- **test `RedesignRouteTests.test_tab_icon_is_the_cat_logo`** [L181-186]: `def test_tab_icon_is_the_cat_logo(self)`
- **test `RedesignRouteTests.test_unknown_paths_stay_closed`** [L188-192]: `def test_unknown_paths_stay_closed(self)`

