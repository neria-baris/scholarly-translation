# `tests/translate/test_planner_fillers.py`

- Source: [tests/translate/test_planner_fillers.py](../../../../../tests/translate/test_planner_fillers.py)
- Kind: python
- Lines: 36

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 4, via unique basename)
- `from scholarly_translation.budget.token_counting import count_tokens, upper_bound_tokens` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 5, via unique basename)

### External (third-party)

- none

### Standard library

- `re` (lines 1)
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

- `LONG_RUN`

## Classes and functions

- **class `PlannerFillerTests(unittest.TestCase)`** [L11-32] - Planning placeholders keep the old byte size (so every byte bound and plan is
- **test `PlannerFillerTests.test_filler_keeps_bytes_and_breaks_runs`** [L15-20]: `def test_filler_keeps_bytes_and_breaks_runs(self)`
- **test `PlannerFillerTests.test_synthetic_planning_text_has_no_long_runs`** [L22-26]: `def test_synthetic_planning_text_has_no_long_runs(self)`
- **test `PlannerFillerTests.test_upper_bound_matches_count_tokens`** [L28-32]: `def test_upper_bound_matches_count_tokens(self)`

