# `tests/core/test_work_journal.py`

- Source: [tests/core/test_work_journal.py](../../../../../tests/core/test_work_journal.py)
- Kind: python
- Lines: 133

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.work_journal import StepCorruptionError, WorkJournal, WorkJournalError, step_identity` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 5, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 3)
- `tempfile` (lines 1)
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

- `RAW_OK`

## Classes and functions

- **class `WorkJournalTests(unittest.TestCase)`** [L13-129]
- **method `WorkJournalTests.setUp`** [L14-17]: `def setUp(self)`
- **method `WorkJournalTests._identity`** [L19-21]: `def _identity(self, prompt_text='prompt', deps=('u1',))`
- **test `WorkJournalTests.test_plan_step_is_idempotent`** [L23-32]: `def test_plan_step_is_idempotent(self)`
- **test `WorkJournalTests.test_full_transition_sequence`** [L34-48]: `def test_full_transition_sequence(self)`
- **test `WorkJournalTests.test_validated_result_replays_in_its_original_key_order`** [L50-65]: `def test_validated_result_replays_in_its_original_key_order(self)`
- **test `WorkJournalTests.test_cannot_receive_before_dispatch`** [L67-73]: `def test_cannot_receive_before_dispatch(self)`
- **test `WorkJournalTests.test_unknown_outcome_blocks_further_transitions`** [L75-86]: `def test_unknown_outcome_blocks_further_transitions(self)`
- **test `WorkJournalTests.test_resume_reparses_received_raw_with_zero_additional_provider_calls`** [L88-102]: `def test_resume_reparses_received_raw_with_zero_additional_provider_calls(self)`
- **test `WorkJournalTests.test_distinct_dependencies_are_distinct_identities`** [L104-107]: `def test_distinct_dependencies_are_distinct_identities(self)`
- **test `WorkJournalTests.test_pause_resume_flags`** [L109-115]: `def test_pause_resume_flags(self)`
- **test `WorkJournalTests.test_opening_empty_file_is_corruption`** [L117-120]: `def test_opening_empty_file_is_corruption(self)`
- **test `WorkJournalTests.test_invalid_raw_shape_rejected`** [L122-129]: `def test_invalid_raw_shape_rejected(self)`

