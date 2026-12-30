# `tests/review/test_output_checks.py`

- Source: [tests/review/test_output_checks.py](../../../../../tests/review/test_output_checks.py)
- Kind: python
- Lines: 52

## Module docstring

> False and missed findings of the deterministic output checks.

## Imports

### Internal (repo files)

- `from scholarly_translation.core import target_languages` -> [scholarly_translation/core/target_languages.py](../../scholarly_translation/core/target_languages.py.md) (line 4, via unique basename)
- `from scholarly_translation.review import output_checks` -> [scholarly_translation/review/output_checks.py](../../scholarly_translation/review/output_checks.py.md) (line 5, via unique basename)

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

- **class `OutputCheckTests(unittest.TestCase)`** [L8-48]
- **method `OutputCheckTests.kinds`** [L11-12]: `def kinds(self, source, target, language='en', **kw)`
- **method `OutputCheckTests.name`** [L14-16]: `def name(self, source, hebrew, target)`
- **test `OutputCheckTests.test_a_name_is_found_in_its_other_correct_spellings`** [L18-26]: `def test_a_name_is_found_in_its_other_correct_spellings(self)`
- **test `OutputCheckTests.test_japanese_sentences_are_counted_without_spaces`** [L28-30]: `def test_japanese_sentences_are_counted_without_spaces(self)`
- **test `OutputCheckTests.test_copied_text_is_found_beside_one_cjk_character`** [L32-35]: `def test_copied_text_is_found_beside_one_cjk_character(self)`
- **test `OutputCheckTests.test_copied_span_is_not_shifted_by_a_formula`** [L37-41]: `def test_copied_span_is_not_shifted_by_a_formula(self)`
- **test `OutputCheckTests.test_term_is_looked_up_as_a_word_in_any_case`** [L43-48]: `def test_term_is_looked_up_as_a_word_in_any_case(self)`

