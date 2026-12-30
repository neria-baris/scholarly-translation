# `tests/learning/test_learning_salvage.py`

- Source: [tests/learning/test_learning_salvage.py](../../../../../tests/learning/test_learning_salvage.py)
- Kind: python
- Lines: 264

## Module docstring

> LEARN-SALVAGE: miscounted spans, partial acceptance, the book notebook and
> book-wide new-word budget, and quick resends of rejected answers. Offline fakes.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.generation import NOTEBOOK_PROMPT_VERSION, PACING_FLOOR_WORDS, book_notebook, build_request, new_foreign_words, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 7, via unique basename)
- `from scholarly_translation.translate.job_blocks import AUTO_RETRY_DELAYS` -> [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 251, via unique basename) (inside a function)
- `from scholarly_translation.learning.service import INVALID_ANSWER_RETRY_DELAYS, LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 252, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `json` (lines 3)
- `pathlib` (lines 250)
- `tempfile` (lines 249)
- `unittest` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_generation import catalog, plan` (line 11): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_generation.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `TEXT`

## Classes and functions

- **function `plan3`** [L16-23]: `def plan3(text=TEXT, words_per_edit=1)`
- **function `edit`** [L26-28]: `def edit(original, start, end, replacement='maison', item_ids=('fr-maison',), unit_id='unit-one')`
- **function `answer`** [L31-34]: `def answer(p, edits, recap=None, **extra)`
- **function `word_catalog`** [L37-43]: `def word_catalog(*words)`
- **class `SpanResolutionTests(unittest.TestCase)`** [L46-168]
- **method `SpanResolutionTests.setUp`** [L47-49]: `def setUp(self)`
- **method `SpanResolutionTests.parse`** [L51-52]: `def parse(self, edits, **kwargs)`
- **test `SpanResolutionTests.test_miscounted_offsets_are_located_by_original_text`** [L54-61]: `def test_miscounted_offsets_are_located_by_original_text(self)`
- **test `SpanResolutionTests.test_off_by_one_after_hebrew_quote_mark`** [L63-70]: `def test_off_by_one_after_hebrew_quote_mark(self)`
- **test `SpanResolutionTests.test_repeated_word_takes_the_nearest_free_occurrence`** [L72-88]: `def test_repeated_word_takes_the_nearest_free_occurrence(self)`
- **test `SpanResolutionTests.test_insertion_and_absent_text_are_dropped_and_alone_rejected`** [L90-95]: `def test_insertion_and_absent_text_are_dropped_and_alone_rejected(self)`
- **test `SpanResolutionTests.test_one_bad_edit_keeps_the_good_one_and_renumbers_recap`** [L97-106]: `def test_one_bad_edit_keeps_the_good_one_and_renumbers_recap(self)`
- **test `SpanResolutionTests.test_repeated_hebrew_context_is_trimmed_to_the_replaced_word`** [L108-123]: `def test_repeated_hebrew_context_is_trimmed_to_the_replaced_word(self)`
- **test `SpanResolutionTests.test_trimming_never_cuts_inside_a_word`** [L125-133]: `def test_trimming_never_cuts_inside_a_word(self)`
- **test `SpanResolutionTests.test_non_ascii_local_reference_is_remapped`** [L135-142]: `def test_non_ascii_local_reference_is_remapped(self)`
- **test `SpanResolutionTests.test_bad_warning_and_unknown_field_are_dropped`** [L144-151]: `def test_bad_warning_and_unknown_field_are_dropped(self)`
- **test `SpanResolutionTests.test_structural_problems_still_reject`** [L153-160]: `def test_structural_problems_still_reject(self)`
- **test `SpanResolutionTests.test_legacy_policies_stay_all_or_nothing`** [L162-168]: `def test_legacy_policies_stay_all_or_nothing(self)`
- **class `BookNotebookTests(unittest.TestCase)`** [L171-244]
- **method `BookNotebookTests.plans`** [L172-178]: `def plans(self, texts)`
- **method `BookNotebookTests.learner`** [L180-182]: `def learner(self, rows)`
- **test `BookNotebookTests.test_word_totals_pacing_and_ranked_learned_items`** [L184-196]: `def test_word_totals_pacing_and_ranked_learned_items(self)`
- **test `BookNotebookTests.test_known_words_replace_everything_new_words_follow_book_budget`** [L198-228]: `def test_known_words_replace_everything_new_words_follow_book_budget(self)`
- **test `BookNotebookTests.test_notebook_prompt_is_a_separate_version`** [L230-244]: `def test_notebook_prompt_is_a_separate_version(self)`
- **class `RetryPacingTests(unittest.TestCase)`** [L247-260]
- **test `RetryPacingTests.test_rejected_answer_resends_quickly_provider_failure_waits`** [L248-260]: `def test_rejected_answer_resends_quickly_provider_failure_waits(self)`

