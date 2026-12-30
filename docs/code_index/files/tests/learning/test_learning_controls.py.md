# `tests/learning/test_learning_controls.py`

- Source: [tests/learning/test_learning_controls.py](../../../../../tests/learning/test_learning_controls.py)
- Kind: python
- Lines: 159

## Module docstring

> Explicit budget/context/output changes preserve data and previous accounting.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 11, via unique basename)

### External (third-party)

- none

### Standard library

- `dataclasses` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 4)
- `tempfile` (lines 5)
- `unittest` (lines 6, 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_integration import configuration` (line 12): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`
- `from learning.test_learning_multilingual import ProposalAdapter, butterfly_book` (line 13): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_multilingual.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `LearningControlRecoveryTests(unittest.TestCase)`** [L16-155]
- **method `LearningControlRecoveryTests.setUp`** [L17-23]: `def setUp(self)`
- **test `LearningControlRecoveryTests.test_a_page_that_shows_another_language_is_refused`** [L25-31]: `def test_a_page_that_shows_another_language_is_refused(self)`
- **test `LearningControlRecoveryTests.test_budget_increase_over_100_resumes_without_erasing_previous_accounting`** [L33-44]: `def test_budget_increase_over_100_resumes_without_erasing_previous_accounting(self)`
- **test `LearningControlRecoveryTests.test_truncated_response_preserved_and_explicit_retry_keeps_held_cost`** [L46-70]: `def test_truncated_response_preserved_and_explicit_retry_keeps_held_cost(self)`
- **test `LearningControlRecoveryTests.test_partial_pause_context_change_and_archive_failure_keep_reading_available`** [L72-102]: `def test_partial_pause_context_change_and_archive_failure_keep_reading_available(self)`
- **test `LearningControlRecoveryTests.test_model_output_capacity_is_reported_without_trimming_source`** [L104-114]: `def test_model_output_capacity_is_reported_without_trimming_source(self)`
- **test `LearningControlRecoveryTests.test_damaged_accounting_is_visible_and_never_dropped_on_retry`** [L116-127]: `def test_damaged_accounting_is_visible_and_never_dropped_on_retry(self)`
- **test `LearningControlRecoveryTests.test_unknown_outcome_requires_a_fresh_choice_for_each_lost_call`** [L129-155]: `def test_unknown_outcome_requires_a_fresh_choice_for_each_lost_call(self)`

