# `tests/translate/test_term_correction.py`

- Source: [tests/translate/test_term_correction.py](../../../../../tests/translate/test_term_correction.py)
- Kind: python
- Lines: 144

## Module docstring

> TRANSLATION-LOGIC D: correcting a name or a term inside a book (pure part, offline).

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 5, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 6, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 7, via unique basename)
- `from scholarly_translation.translate import term_correction` -> [scholarly_translation/translate/term_correction.py](../../scholarly_translation/translate/term_correction.py.md) (line 8, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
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

- `SENLIN`

## Classes and functions

- **function `unit`** [L11-13]: `def unit(uid, source, target, **extra)`
- **function `book`** [L16-22]: `def book(units, names=(), ops=())`
- **class `NameTests(unittest.TestCase)`** [L29-123]
- **method `NameTests.replace`** [L30-31]: `def replace(self, old, new, text, others=())`
- **test `NameTests.test_whole_words_prefixes_and_niqqud`** [L33-40]: `def test_whole_words_prefixes_and_niqqud(self)`
- **test `NameTests.test_surname_alone_is_corrected_too_unless_shared`** [L42-44]: `def test_surname_alone_is_corrected_too_unless_shared(self)`
- **test `NameTests.test_surname_of_a_family_changes_once_the_other_names_are_corrected`** [L46-56]: `def test_surname_of_a_family_changes_once_the_other_names_are_corrected(self)`
- **test `NameTests.test_a_name_that_is_also_an_ordinary_word_is_never_replaced_as_text`** [L58-78]: `def test_a_name_that_is_also_an_ordinary_word_is_never_replaced_as_text(self)`
- **test `NameTests.test_preview_changes_nothing_and_apply_keeps_the_earlier_text`** [L80-102]: `def test_preview_changes_nothing_and_apply_keeps_the_earlier_text(self)`
- **test `NameTests.test_review_of_a_unit_corrected_before_it_reads_the_new_text`** [L104-107]: `def test_review_of_a_unit_corrected_before_it_reads_the_new_text(self)`
- **test `NameTests.test_chapters_not_started_get_the_corrected_form`** [L109-114]: `def test_chapters_not_started_get_the_corrected_form(self)`
- **test `NameTests.test_refusals`** [L116-123]: `def test_refusals(self)`
- **class `TermTests(unittest.TestCase)`** [L126-140]
- **test `TermTests.test_term_is_queued_for_the_model_not_replaced`** [L127-140]: `def test_term_is_queued_for_the_model_not_replaced(self)`

