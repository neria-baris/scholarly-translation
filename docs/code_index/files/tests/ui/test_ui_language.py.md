# `tests/ui/test_ui_language.py`

- Source: [tests/ui/test_ui_language.py](../../../../../tests/ui/test_ui_language.py)
- Kind: python
- Lines: 215

## Module docstring

> Static and node checks for UI-EN: English interface switch for the main UI.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `html` (lines 8)
- `json` (lines 2)
- `pathlib` (lines 9)
- `re` (lines 3)
- `shutil` (lines 4)
- `subprocess` (lines 5)
- `tempfile` (lines 6)
- `unittest` (lines 7)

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

- `DYNAMIC_IDS`
- `HEBREW`
- `ROOT`
- `UI_DIR`
- `VOID`

## Classes and functions

- **function `_read`** [L24-25]: `def _read(name)`
- **class `_Collect(HTMLParser)`** [L28-55] - Collects Hebrew-bearing elements and the i18n keys they declare.
- **method `_Collect.__init__`** [L31-33]: `def __init__(self)`
- **method `_Collect.handle_starttag`** [L35-46]: `def handle_starttag(self, tag, attrs)`
- **method `_Collect.handle_endtag`** [L48-50]: `def handle_endtag(self, tag)`
- **method `_Collect.handle_data`** [L52-55]: `def handle_data(self, data)`
- **function `_tables`** [L58-63]: `def _tables()`
- **class `StaticTests(unittest.TestCase)`** [L66-125]
- **method `StaticTests.setUp`** [L67-68]: `def setUp(self)`
- **test `StaticTests.test_language_button_in_header`** [L70-74]: `def test_language_button_in_header(self)`
- **test `StaticTests.test_preference_persisted_with_try_catch`** [L76-80]: `def test_preference_persisted_with_try_catch(self)`
- **test `StaticTests.test_lang_and_dir_switching`** [L82-85]: `def test_lang_and_dir_switching(self)`
- **test `StaticTests.test_switch_does_not_reload_or_reset_review`** [L87-95]: `def test_switch_does_not_reload_or_reset_review(self)`
- **test `StaticTests.test_hebrew_target_stays_rtl`** [L97-100]: `def test_hebrew_target_stays_rtl(self)`
- **test `StaticTests.test_every_hebrew_element_has_english_entry`** [L102-105]: `def test_every_hebrew_element_has_english_entry(self)`
- **test `StaticTests.test_hebrew_literals_in_js_are_wrapped`** [L107-112]: `def test_hebrew_literals_in_js_are_wrapped(self)`
- **test `StaticTests.test_dynamic_elements_listed_exist`** [L114-116]: `def test_dynamic_elements_listed_exist(self)`
- **test `StaticTests.test_free_form_server_text_rendered_dir_auto`** [L118-121]: `def test_free_form_server_text_rendered_dir_auto(self)`
- **test `StaticTests.test_forward_arrows_flip`** [L123-125]: `def test_forward_arrows_flip(self)`
- **class `TableTests(unittest.TestCase)`** [L129-211] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `TableTests.setUpClass`** [L131-134]: `def setUpClass(cls)` decorators: @classmethod
- **test `TableTests.test_syntax`** [L136-137]: `def test_syntax(self)`
- **test `TableTests.test_every_html_key_has_english`** [L139-147]: `def test_every_html_key_has_english(self)`
- **test `TableTests.test_english_values_are_english`** [L149-155]: `def test_english_values_are_english(self)`
- **test `TableTests.test_markup_matches_hebrew_structure`** [L157-163]: `def test_markup_matches_hebrew_structure(self)`
- **test `TableTests.test_known_server_stage_labels_mapped`** [L165-179]: `def test_known_server_stage_labels_mapped(self)`
- **test `TableTests.test_stage_label_function_and_cross_window_pattern`** [L181-200]: `def test_stage_label_function_and_cross_window_pattern(self)`
- **test `TableTests.test_english_terms_match_help_page`** [L202-211]: `def test_english_terms_match_help_page(self)`

