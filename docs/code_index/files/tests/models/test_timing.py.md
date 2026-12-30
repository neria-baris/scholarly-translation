# `tests/models/test_timing.py`

- Source: [tests/models/test_timing.py](../../../../../tests/models/test_timing.py)
- Kind: python
- Lines: 69

## Module docstring

> Time estimate beside the cost estimate: pure planning, no provider calls.

## Imports

### Internal (repo files)

- `from _long_docs_synth import configuration, synthetic_structure` -> [tests/_long_docs_synth.py](../_long_docs_synth.py.md) (line 8, via sys.path edit)
- `from scholarly_translation.models.timing import DEFAULT_PROFILE, OUTPUT_SHARE, PROFILES, call_seconds, planned_seconds` -> [scholarly_translation/models/timing.py](../../scholarly_translation/models/timing.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 12, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 4)
- `sys` (lines 2)
- `unittest` (lines 3)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 6: `str(Path(__file__).resolve().parents[1])` -> `tests`

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `CallSecondsTests(unittest.TestCase)`** [L15-35]
- **test `CallSecondsTests.test_measured_profile_grows_with_tokens`** [L16-19]: `def test_measured_profile_grows_with_tokens(self)`
- **test `CallSecondsTests.test_unmeasured_model_uses_the_slowest_measured_profile`** [L21-25]: `def test_unmeasured_model_uses_the_slowest_measured_profile(self)`
- **test `CallSecondsTests.test_mock_takes_no_time`** [L27-29]: `def test_mock_takes_no_time(self)`
- **test `CallSecondsTests.test_planned_range_is_ordered`** [L31-35]: `def test_planned_range_is_ordered(self)`
- **class `PlanTimingTests(unittest.TestCase)`** [L38-65]
- **method `PlanTimingTests.setUpClass`** [L40-43]: `def setUpClass(cls)` decorators: @classmethod
- **method `PlanTimingTests.plan`** [L45-46]: `def plan(self, quality)`
- **test `PlanTimingTests.test_totals_sum_the_roles_and_the_range_is_ordered`** [L48-56]: `def test_totals_sum_the_roles_and_the_range_is_ordered(self)`
- **test `PlanTimingTests.test_expected_translation_time_follows_the_first_pass_batches`** [L58-62]: `def test_expected_translation_time_follows_the_first_pass_batches(self)`
- **test `PlanTimingTests.test_review_adds_time`** [L64-65]: `def test_review_adds_time(self)`

