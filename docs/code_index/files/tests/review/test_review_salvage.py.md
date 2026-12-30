# `tests/review/test_review_salvage.py`

- Source: [tests/review/test_review_salvage.py](../../../../../tests/review/test_review_salvage.py)
- Kind: python
- Lines: 125

## Module docstring

> REVIEW-EFFECT salvage: saved review answers an older parser rejected are re-read
> without a provider call; the chapter is reopened and the resume runs the correction.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 12, via unique basename)
- `from scholarly_translation.review import review_salvage` -> [scholarly_translation/review/review_salvage.py](../../scholarly_translation/review/review_salvage.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 16, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 17, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 22, via unique basename)

### External (third-party)

- `tests` (lines 20, 21)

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

- `CORRECTED`

## Classes and functions

- **class `ReviewSalvageTests(unittest.TestCase)`** [L27-119]
- **method `ReviewSalvageTests.setUpClass`** [L29-36]: `def setUpClass(cls)` decorators: @classmethod
- **method `ReviewSalvageTests.tearDownClass`** [L39-40]: `def tearDownClass(cls)` decorators: @classmethod
- **method `ReviewSalvageTests.setUp`** [L42-45]: `def setUp(self)`
- **method `ReviewSalvageTests.factory`** [L47-72]: `def factory(self, role, descriptor)`
- **method `ReviewSalvageTests.execute`** [L74-77]: `def execute(self, job)`
- **test `ReviewSalvageTests.test_rejected_saved_review_is_recovered_and_corrected_on_resume`** [L79-108]: `def test_rejected_saved_review_is_recovered_and_corrected_on_resume(self)`
- **test `ReviewSalvageTests.test_recheck_without_saved_answers_changes_nothing`** [L110-119]: `def test_recheck_without_saved_answers_changes_nothing(self)`

