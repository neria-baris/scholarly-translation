# `tests/review/test_review_suggestions.py`

- Source: [tests/review/test_review_suggestions.py](../../../../../tests/review/test_review_suggestions.py)
- Kind: python
- Lines: 194

## Module docstring

> REVIEW-SUGGESTIONS: review suggestions (any unit-review issue, chapter-QA Hebrew quality) are
> applied automatically, each once; finished books get their unsent suggestions on resume.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 14, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 15, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 19, via unique basename)

### External (third-party)

- `tests` (lines 17, 18)

### Standard library

- `json` (lines 3)
- `pathlib` (lines 7)
- `re` (lines 4)
- `tempfile` (lines 5)
- `types` (lines 8)
- `unittest` (lines 6, 9)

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

- `CALM`
- `CORRECTED`
- `WHALE_REVIEW`

## Classes and functions

- **class `ReviewSuggestionTests(unittest.TestCase)`** [L30-190]
- **method `ReviewSuggestionTests.setUpClass`** [L32-40]: `def setUpClass(cls)` decorators: @classmethod
- **method `ReviewSuggestionTests.tearDownClass`** [L43-44]: `def tearDownClass(cls)` decorators: @classmethod
- **method `ReviewSuggestionTests.setUp`** [L46-54]: `def setUp(self)`
- **method `ReviewSuggestionTests.factory`** [L56-86]: `def factory(self, role, descriptor)`
- **method `ReviewSuggestionTests.job`** [L88-91]: `def job(self)`
- **method `ReviewSuggestionTests.execute`** [L93-96]: `def execute(self, job)`
- **method `ReviewSuggestionTests.unit`** [L98-99]: `def unit(self, job, uid)`
- **test `ReviewSuggestionTests.test_which_issues_apply_automatically`** [L101-107]: `def test_which_issues_apply_automatically(self)`
- **test `ReviewSuggestionTests.test_new_job_applies_minor_and_hebrew_quality_suggestions_once`** [L109-121]: `def test_new_job_applies_minor_and_hebrew_quality_suggestions_once(self)`
- **test `ReviewSuggestionTests.test_an_omission_only_the_recheck_reports_is_corrected_once_more`** [L123-140]: `def test_an_omission_only_the_recheck_reports_is_corrected_once_more(self)`
- **test `ReviewSuggestionTests.test_minor_consistency_stays_a_retained_note`** [L142-148]: `def test_minor_consistency_stays_a_retained_note(self)`
- **method `ReviewSuggestionTests.legacy_book`** [L150-161]: `def legacy_book(self)` - A book finished before 2026-10-10: only the old rule's issues were corrected.
- **test `ReviewSuggestionTests.test_finished_book_gets_its_unsent_suggestions_once`** [L163-182]: `def test_finished_book_gets_its_unsent_suggestions_once(self)`
- **test `ReviewSuggestionTests.test_human_edits_and_rewritten_spans_are_left_alone`** [L184-190]: `def test_human_edits_and_rewritten_spans_are_left_alone(self)`

