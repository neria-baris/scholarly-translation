# `tests/ui/test_ui_redesign.py`

- Source: [tests/ui/test_ui_redesign.py](../../../../../tests/ui/test_ui_redesign.py)
- Kind: python
- Lines: 182

## Module docstring

> UI-LIBRARY-REDESIGN: theme layer, bundled typeface, logo and the library cat (contract
> audit/contracts/ui_library_redesign.md). Static text checks plus a live route check.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 10, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 6)
- `pathlib` (lines 7)
- `re` (lines 3)
- `threading` (lines 4)
- `unittest` (lines 5)
- `urllib` (lines 8, 175)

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

- **function `_read`** [L15-16]: `def _read(name)`
- **class `RedesignStaticTests(unittest.TestCase)`** [L19-64]
- **method `RedesignStaticTests.setUpClass`** [L21-26]: `def setUpClass(cls)` decorators: @classmethod
- **test `RedesignStaticTests.test_theme_and_cat_load_after_the_base_styles_and_before_the_app`** [L28-31]: `def test_theme_and_cat_load_after_the_base_styles_and_before_the_app(self)`
- **test `RedesignStaticTests.test_logo_and_tab_icon`** [L33-41]: `def test_logo_and_tab_icon(self)`
- **test `RedesignStaticTests.test_cat_perches_mark_real_surfaces`** [L43-47]: `def test_cat_perches_mark_real_surfaces(self)`
- **test `RedesignStaticTests.test_no_remote_resources`** [L49-53]: `def test_no_remote_resources(self)`
- **test `RedesignStaticTests.test_cat_is_local_and_decorative`** [L55-60]: `def test_cat_is_local_and_decorative(self)`
- **test `RedesignStaticTests.test_app_hooks_are_guarded`** [L62-64]: `def test_app_hooks_are_guarded(self)`
- **class `ShelfTests(unittest.TestCase)`** [L67-99] - Stage 2: the shelf is built from the rendered list items and keeps their handlers.
- **method `ShelfTests.setUpClass`** [L71-75]: `def setUpClass(cls)` decorators: @classmethod
- **test `ShelfTests.test_shelf_loads_between_the_cat_and_the_app`** [L77-81]: `def test_shelf_loads_between_the_cat_and_the_app(self)`
- **test `ShelfTests.test_every_library_render_rebuilds_the_shelf`** [L83-87]: `def test_every_library_render_rebuilds_the_shelf(self)`
- **test `ShelfTests.test_shelf_moves_whole_items_so_their_actions_keep_working`** [L89-93]: `def test_shelf_moves_whole_items_so_their_actions_keep_working(self)`
- **test `ShelfTests.test_books_are_matte`** [L95-99]: `def test_books_are_matte(self)`
- **class `StartScreenTests(unittest.TestCase)`** [L102-126] - Stage 3: grouped options and option cards over the original selects.
- **method `StartScreenTests.setUpClass`** [L106-109]: `def setUpClass(cls)` decorators: @classmethod
- **test `StartScreenTests.test_options_are_grouped_and_every_field_kept`** [L111-118]: `def test_options_are_grouped_and_every_field_kept(self)`
- **test `StartScreenTests.test_cards_write_the_select_and_follow_it`** [L120-126]: `def test_cards_write_the_select_and_follow_it(self)`
- **class `ResultFixTests(unittest.TestCase)`** [L129-134]
- **test `ResultFixTests.test_auto_quality_label_returns_a_value`** [L130-134]: `def test_auto_quality_label_returns_a_value(self)`
- **class `LearningWindowTests(unittest.TestCase)`** [L137-145]
- **test `LearningWindowTests.test_learning_window_shares_the_look_and_the_cat`** [L138-145]: `def test_learning_window_shares_the_look_and_the_cat(self)`
- **class `RedesignRouteTests(unittest.TestCase)`** [L148-178]
- **method `RedesignRouteTests.setUp`** [L149-153]: `def setUp(self)`
- **method `RedesignRouteTests.tearDown`** [L155-157]: `def tearDown(self)`
- **test `RedesignRouteTests.test_new_static_files_are_served`** [L159-165]: `def test_new_static_files_are_served(self)`
- **test `RedesignRouteTests.test_tab_icon_is_the_cat_logo`** [L167-172]: `def test_tab_icon_is_the_cat_logo(self)`
- **test `RedesignRouteTests.test_unknown_paths_stay_closed`** [L174-178]: `def test_unknown_paths_stay_closed(self)`

