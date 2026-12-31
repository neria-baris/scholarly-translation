# `tests/translate/test_overlapping_chapters.py`

- Source: [tests/translate/test_overlapping_chapters.py](../../../../../tests/translate/test_overlapping_chapters.py)
- Kind: python
- Lines: 261

## Module docstring

> OVERLAP-1: several chapters in work together (offline, fake adapter).

## Imports

### Internal (repo files)

- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 12, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 13, via unique basename)
- `from scholarly_translation.models import timing` -> [scholarly_translation/models/timing.py](../../scholarly_translation/models/timing.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 15, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate import term_correction` -> [scholarly_translation/translate/term_correction.py](../../scholarly_translation/translate/term_correction.py.md) (line 19, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 20, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 21, via unique basename)

### External (third-party)

- `tests` (lines 23, 24, 239, 248)

### Standard library

- `dataclasses` (lines 2)
- `json` (lines 3)
- `pathlib` (lines 10)
- `re` (lines 4)
- `tempfile` (lines 5)
- `threading` (lines 6)
- `time` (lines 7)
- `unittest` (lines 8, 9)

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

- **class `OverlappingChaptersTests(unittest.TestCase)`** [L28-234]
- **method `OverlappingChaptersTests.job`** [L33-36]: `def job(self, overlap=True, budget=30)`
- **method `OverlappingChaptersTests.adapters`** [L38-70]: `def adapters(self, before=lambda kind, prompt: None, finding=False)` - The harness's answers; ``before`` runs first, ``finding`` lets every review ask for a correction.
- **method `OverlappingChaptersTests.chapter_of`** [L73-74]: `def chapter_of(prompt)` decorators: @staticmethod
- **method `OverlappingChaptersTests.outcome`** [L76-77]: `def outcome(self, job)`
- **test `OverlappingChaptersTests.test_a_chapter_starts_on_the_draft_of_the_one_before_and_ends_in_order`** [L79-109]: `def test_a_chapter_starts_on_the_draft_of_the_one_before_and_ends_in_order(self)`
- **test `OverlappingChaptersTests.test_a_pause_and_a_resume_pay_for_nothing_twice`** [L111-136]: `def test_a_pause_and_a_resume_pay_for_nothing_twice(self)`
- **test `OverlappingChaptersTests.test_a_failed_call_stops_the_other_chapters_and_a_retry_finishes`** [L138-154]: `def test_a_failed_call_stops_the_other_chapters_and_a_retry_finishes(self)`
- **test `OverlappingChaptersTests.test_the_smallest_allowed_budget_is_enough`** [L156-179]: `def test_the_smallest_allowed_budget_is_enough(self)`
- **test `OverlappingChaptersTests.test_a_job_dearer_than_planned_stops_inside_its_budget_and_goes_on_after_a_raise`** [L181-203]: `def test_a_job_dearer_than_planned_stops_inside_its_budget_and_goes_on_after_a_raise(self)`
- **test `OverlappingChaptersTests.test_no_room_beside_the_others_finishes_one_chapter_alone`** [L205-219]: `def test_no_room_beside_the_others_finishes_one_chapter_alone(self)`
- **test `OverlappingChaptersTests.test_outlines_are_optional_and_bounded`** [L221-228]: `def test_outlines_are_optional_and_bounded(self)`
- **test `OverlappingChaptersTests.test_a_term_fix_renews_the_notebook_of_unfinished_reviews`** [L230-234]: `def test_a_term_fix_renews_the_notebook_of_unfinished_reviews(self)`
- **class `OverlapSettingTests(unittest.TestCase)`** [L237-257]
- **test `OverlapSettingTests.test_the_choice_is_saved_only_when_made_with_a_configured_model`** [L238-245]: `def test_the_choice_is_saved_only_when_made_with_a_configured_model(self)`
- **test `OverlapSettingTests.test_the_estimate_follows_the_choice_from_four_chapters`** [L247-257]: `def test_the_estimate_follows_the_choice_from_four_chapters(self)`

