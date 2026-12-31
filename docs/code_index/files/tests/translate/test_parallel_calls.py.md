# `tests/translate/test_parallel_calls.py`

- Source: [tests/translate/test_parallel_calls.py](../../../../../tests/translate/test_parallel_calls.py)
- Kind: python
- Lines: 213

## Module docstring

> SPEED-1: calls that do not depend on each other run together (offline, fake adapter).

## Imports

### Internal (repo files)

- `from scholarly_translation.budget.runtime_controls import ControlStore, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate import job_blocks` -> [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 15, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 2)
- `pathlib` (lines 8)
- `tempfile` (lines 3)
- `threading` (lines 4)
- `time` (lines 5)
- `types` (lines 9)
- `unittest` (lines 6, 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from translate.test_pipeline_recovery_contract import configuration` (line 17): `scholarly_translation/translate/__init__.py`, `tests/translate/test_pipeline_recovery_contract.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `ParallelCallTests(unittest.TestCase)`** [L20-209]
- **method `ParallelCallTests.setUp`** [L21-30]: `def setUp(self)`
- **method `ParallelCallTests.factory`** [L32-43]: `def factory(self, answer)`
- **method `ParallelCallTests.run_group`** [L45-53]: `def run_group(self, prompts, answer, hard=5.0, tail=0.0)`
- **method `ParallelCallTests.good`** [L56-58]: `def good(prompt, model)` decorators: @staticmethod
- **test `ParallelCallTests.test_a_unit_cut_short_or_doubled_is_asked_for_once_more`** [L60-105]: `def test_a_unit_cut_short_or_doubled_is_asked_for_once_more(self)`
- **test `ParallelCallTests.test_the_end_of_a_run_names_the_units_that_may_lack_text`** [L107-120]: `def test_the_end_of_a_run_names_the_units_that_may_lack_text(self)`
- **test `ParallelCallTests.test_an_answer_by_paragraphs_becomes_one_by_units`** [L122-135]: `def test_an_answer_by_paragraphs_becomes_one_by_units(self)`
- **test `ParallelCallTests.test_only_an_epub_whose_lines_are_paragraphs_is_first_asked_by_paragraphs`** [L137-145]: `def test_only_an_epub_whose_lines_are_paragraphs_is_first_asked_by_paragraphs(self)`
- **test `ParallelCallTests.test_runs_together_and_applies_in_order`** [L147-159]: `def test_runs_together_and_applies_in_order(self)`
- **test `ParallelCallTests.test_a_lost_call_keeps_the_answers_of_its_peers`** [L161-182]: `def test_a_lost_call_keeps_the_answers_of_its_peers(self)`
- **test `ParallelCallTests.test_a_pause_stops_the_waiting_calls_and_keeps_the_running_ones`** [L184-193]: `def test_a_pause_stops_the_waiting_calls_and_keeps_the_running_ones(self)`
- **test `ParallelCallTests.test_reservations_of_peers_do_not_refuse_a_call_that_fits_alone`** [L195-201]: `def test_reservations_of_peers_do_not_refuse_a_call_that_fits_alone(self)`
- **test `ParallelCallTests.test_a_call_left_in_flight_by_an_earlier_run_blocks_the_group`** [L203-209]: `def test_a_call_left_in_flight_by_an_earlier_run_blocks_the_group(self)`

