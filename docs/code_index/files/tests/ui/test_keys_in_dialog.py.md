# `tests/ui/test_keys_in_dialog.py`

- Source: [tests/ui/test_keys_in_dialog.py](../../../../../tests/ui/test_keys_in_dialog.py)
- Kind: python
- Lines: 56

## Module docstring

> API keys are entered, remembered and deleted only in the key window (the key icon in the header);
> the translation options and the resume step only say what is missing and open it (user request 2026-11-05).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `pathlib` (lines 5)
- `re` (lines 3)
- `unittest` (lines 4)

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

- `UI`

## Classes and functions

- **function `_section`** [L10-12]: `def _section(html, start, end)`
- **class `KeysLiveInTheKeyWindowTests(unittest.TestCase)`** [L15-52]
- **method `KeysLiveInTheKeyWindowTests.setUpClass`** [L17-22]: `def setUpClass(cls)` decorators: @classmethod
- **test `KeysLiveInTheKeyWindowTests.test_the_key_window_holds_entry_remember_save_and_delete`** [L24-27]: `def test_the_key_window_holds_entry_remember_save_and_delete(self)`
- **test `KeysLiveInTheKeyWindowTests.test_translation_options_have_no_key_entry`** [L29-33]: `def test_translation_options_have_no_key_entry(self)`
- **test `KeysLiveInTheKeyWindowTests.test_resume_opens_the_key_window`** [L35-41]: `def test_resume_opens_the_key_window(self)`
- **test `KeysLiveInTheKeyWindowTests.test_fields_cover_the_chosen_models_and_are_not_wiped_while_typing`** [L43-46]: `def test_fields_cover_the_chosen_models_and_are_not_wiped_while_typing(self)`
- **test `KeysLiveInTheKeyWindowTests.test_saving_rechecks_the_translation_and_the_resume_step`** [L48-52]: `def test_saving_rechecks_the_translation_and_the_resume_step(self)`

