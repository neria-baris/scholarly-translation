# `tests/ui/test_account_sync.py`

- Source: [tests/ui/test_account_sync.py](../../../../../tests/ui/test_account_sync.py)
- Kind: python
- Lines: 82

## Module docstring

> One OpenAI account state across the app, project reasoning defaults, and the blinking key light
> (user requests 2026-11-05).

## Imports

### Internal (repo files)

- `from scholarly_translation.models import catalog` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 52, via unique basename) (inside a function)
- `from scholarly_translation.models import catalog` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 58, via unique basename) (inside a function)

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

- **function `_read`** [L10-11]: `def _read(name)`
- **class `AccountStateIsSharedTests(unittest.TestCase)`** [L14-47]
- **method `AccountStateIsSharedTests.setUpClass`** [L16-17]: `def setUpClass(cls)` decorators: @classmethod
- **test `AccountStateIsSharedTests.test_card_and_window_announce_changes_to_each_other`** [L19-24]: `def test_card_and_window_announce_changes_to_each_other(self)`
- **test `AccountStateIsSharedTests.test_card_takes_the_windows_state_and_rechecks_what_needs_a_key`** [L26-30]: `def test_card_takes_the_windows_state_and_rechecks_what_needs_a_key(self)`
- **test `AccountStateIsSharedTests.test_only_real_changes_are_announced`** [L32-35]: `def test_only_real_changes_are_announced(self)`
- **test `AccountStateIsSharedTests.test_other_windows_and_returning_from_the_consent_page`** [L37-43]: `def test_other_windows_and_returning_from_the_consent_page(self)`
- **test `AccountStateIsSharedTests.test_key_field_says_the_account_covers_openai`** [L45-47]: `def test_key_field_says_the_account_covers_openai(self)`
- **class `ReasoningDefaultsTests(unittest.TestCase)`** [L50-67]
- **test `ReasoningDefaultsTests.test_luna_low_and_sol_medium_by_default`** [L51-55]: `def test_luna_low_and_sol_medium_by_default(self)`
- **test `ReasoningDefaultsTests.test_every_default_is_a_listed_value`** [L57-61]: `def test_every_default_is_a_listed_value(self)`
- **test `ReasoningDefaultsTests.test_no_caller_reads_the_first_listed_value_directly`** [L63-67]: `def test_no_caller_reads_the_first_listed_value_directly(self)`
- **class `KeyLightTests(unittest.TestCase)`** [L70-78]
- **test `KeyLightTests.test_any_key_makes_the_light_blink_green_unless_reduced_motion`** [L71-78]: `def test_any_key_makes_the_light_blink_green_unless_reduced_motion(self)`

