# `tests/learning/test_learning_catalog_v2.py`

- Source: [tests/learning/test_learning_catalog_v2.py](../../../../../tests/learning/test_learning_catalog_v2.py)
- Kind: python
- Lines: 55

## Module docstring

> Frequency coverage, compatibility and honest eligibility of the teaching catalog.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.catalog import WORDLIST_DIR, load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.contracts import new_learner, fixture_source, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.planner import plan_book` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 8, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 2)
- `pathlib` (lines 3)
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

- `ROOT`

## Classes and functions

- **class `ExpandedCatalogTests(unittest.TestCase)`** [L13-51]
- **test `ExpandedCatalogTests.test_all_source500_forms_are_present_without_losing_previous_items`** [L14-24]: `def test_all_source500_forms_are_present_without_losing_previous_items(self)`
- **test `ExpandedCatalogTests.test_added_meanings_and_frequency_ids_are_not_empty_or_invented_ranks`** [L26-39]: `def test_added_meanings_and_frequency_ids_are_not_empty_or_invented_ranks(self)`
- **test `ExpandedCatalogTests.test_uncertain_corpus_token_is_retained_but_not_taught_as_a_french_word`** [L41-51]: `def test_uncertain_corpus_token_is_retained_but_not_taught_as_a_french_word(self)`

