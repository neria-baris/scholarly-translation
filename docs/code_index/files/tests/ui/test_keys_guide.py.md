# `tests/ui/test_keys_guide.py`

- Source: [tests/ui/test_keys_guide.py](../../../../../tests/ui/test_keys_guide.py)
- Kind: python
- Lines: 70

## Module docstring

> Static checks for the C4 bring-your-own-key guide.

## Imports

### Internal (repo files)

- `from scholarly_translation.models.catalog import CATALOG_VERSION, resolve` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 55, via unique basename) (inside a function)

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

- `LINKS`
- `UI_DIR`

## Classes and functions

- **class `KeysGuideTests(unittest.TestCase)`** [L17-66]
- **method `KeysGuideTests.setUpClass`** [L19-22]: `def setUpClass(cls)` decorators: @classmethod
- **test `KeysGuideTests.test_lang_and_dir`** [L24-26]: `def test_lang_and_dir(self)`
- **test `KeysGuideTests.test_all_links_exact_and_safe`** [L28-35]: `def test_all_links_exact_and_safe(self)`
- **test `KeysGuideTests.test_no_external_resources`** [L37-42]: `def test_no_external_resources(self)`
- **test `KeysGuideTests.test_content`** [L44-52]: `def test_content(self)`
- **test `KeysGuideTests.test_rates_match_catalogue`** [L54-58]: `def test_rates_match_catalogue(self)`
- **test `KeysGuideTests.test_linked_from_key_dialog_and_start_panel`** [L60-66]: `def test_linked_from_key_dialog_and_start_panel(self)`

