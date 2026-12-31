# `tests/translate/test_long_docs_integration.py`

- Source: [tests/translate/test_long_docs_integration.py](../../../../../tests/translate/test_long_docs_integration.py)
- Kind: python
- Lines: 153

## Module docstring

> LONG-DOCS integration: structural chapters + size fitting + unit policy wired
> into preview and the real chapter engine, with persisted groups for resume.
> Offline: mock adapters only, no provider/network calls.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 17, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 18, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 19, via unique basename)

### External (third-party)

- `tests` (lines 21)

### Standard library

- `json` (lines 4)
- `pathlib` (lines 10)
- `re` (lines 5)
- `tempfile` (lines 6)
- `time` (lines 7)
- `types` (lines 11)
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

- `_TITLE_RE`

## Classes and functions

- **function `config_dict`** [L26-34]: `def config_dict(translator_output=128000)`
- **class `LongDocsIntegrationTests(unittest.TestCase)`** [L37-149]
- **method `LongDocsIntegrationTests.setUpClass`** [L39-45]: `def setUpClass(cls)` decorators: @classmethod
- **method `LongDocsIntegrationTests.tearDownClass`** [L48-49]: `def tearDownClass(cls)` decorators: @classmethod
- **method `LongDocsIntegrationTests.setUp`** [L51-59]: `def setUp(self)`
- **method `LongDocsIntegrationTests.job`** [L61-63]: `def job(self, quality='fast')`
- **method `LongDocsIntegrationTests.factory`** [L65-82]: `def factory(self, pause_after=None)`
- **method `LongDocsIntegrationTests.execute`** [L84-87]: `def execute(self, job, factory)`
- **test `LongDocsIntegrationTests.test_long_book_translates_chapter_by_chapter`** [L89-104]: `def test_long_book_translates_chapter_by_chapter(self)`
- **test `LongDocsIntegrationTests.test_pause_resume_keeps_groups_and_never_resends`** [L106-118]: `def test_pause_resume_keeps_groups_and_never_resends(self)`
- **test `LongDocsIntegrationTests.test_job_planned_before_persisted_groups_is_never_regrouped`** [L120-125]: `def test_job_planned_before_persisted_groups_is_never_regrouped(self)`
- **test `LongDocsIntegrationTests.test_persisted_groups_must_cover_the_units`** [L127-131]: `def test_persisted_groups_must_cover_the_units(self)`
- **test `LongDocsIntegrationTests.test_preview_uses_real_chapters_quickly`** [L133-142]: `def test_preview_uses_real_chapters_quickly(self)`
- **test `LongDocsIntegrationTests.test_small_output_translator_narrows_units_instead_of_failing`** [L144-149]: `def test_small_output_translator_narrows_units_instead_of_failing(self)`

