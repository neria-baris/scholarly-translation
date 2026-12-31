# `tests/core/test_typography.py`

- Source: [tests/core/test_typography.py](../../../../../tests/core/test_typography.py)
- Kind: python
- Lines: 56

## Module docstring

> CLEAN-TEXT-1: mechanical clean-up of a translated unit.

## Imports

### Internal (repo files)

- `from scholarly_translation.core import target_languages, typography` -> [scholarly_translation/core/target_languages.py](../../scholarly_translation/core/target_languages.py.md), [scholarly_translation/core/typography.py](../../scholarly_translation/core/typography.py.md) (line 4, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 2)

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

- none

## Classes and functions

- **class `TypographyTests(unittest.TestCase)`** [L7-52]
- **test `TypographyTests.test_one_form_for_each_mark`** [L8-16]: `def test_one_form_for_each_mark(self)`
- **test `TypographyTests.test_dialogue_of_a_french_novel`** [L18-26]: `def test_dialogue_of_a_french_novel(self)`
- **test `TypographyTests.test_guillemets_around_a_sign_or_one_word`** [L28-32]: `def test_guillemets_around_a_sign_or_one_word(self)`
- **test `TypographyTests.test_a_sign_that_opens_a_paragraph_is_not_lost`** [L34-38]: `def test_a_sign_that_opens_a_paragraph_is_not_lost(self)`
- **test `TypographyTests.test_leaves_what_is_not_a_typing_matter`** [L40-46]: `def test_leaves_what_is_not_a_typing_matter(self)`
- **test `TypographyTests.test_defects`** [L48-52]: `def test_defects(self)`

