# `tests/ui/test_help_en.py`

- Source: [tests/ui/test_help_en.py](../../../../../tests/ui/test_help_en.py)
- Kind: python
- Lines: 65

## Module docstring

> Text-level checks for the bilingual help page.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `pathlib` (lines 4)
- `re` (lines 2)
- `unittest` (lines 3)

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

- `HELP`

## Classes and functions

- **class `HelpEnglishTests(unittest.TestCase)`** [L9-61]
- **method `HelpEnglishTests.setUpClass`** [L11-16]: `def setUpClass(cls)` decorators: @classmethod
- **test `HelpEnglishTests.test_both_containers_exist_and_hebrew_is_default`** [L18-22]: `def test_both_containers_exist_and_hebrew_is_default(self)`
- **test `HelpEnglishTests.test_same_number_of_sections`** [L24-30]: `def test_same_number_of_sections(self)`
- **test `HelpEnglishTests.test_placeholders_in_both_languages`** [L32-35]: `def test_placeholders_in_both_languages(self)`
- **test `HelpEnglishTests.test_language_script`** [L37-42]: `def test_language_script(self)`
- **test `HelpEnglishTests.test_english_nav_points_to_english_ids`** [L44-52]: `def test_english_nav_points_to_english_ids(self)`
- **test `HelpEnglishTests.test_hebrew_links_stay_hebrew`** [L54-57]: `def test_hebrew_links_stay_hebrew(self)`
- **test `HelpEnglishTests.test_ids_unique`** [L59-61]: `def test_ids_unique(self)`

