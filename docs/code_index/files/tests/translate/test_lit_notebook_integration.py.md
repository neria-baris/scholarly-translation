# `tests/translate/test_lit_notebook_integration.py`

- Source: [tests/translate/test_lit_notebook_integration.py](../../../../../tests/translate/test_lit_notebook_integration.py)
- Kind: python
- Lines: 423

## Module docstring

> LIT-NOTEBOOK integration: rolling book notebook wired into the chapter engine,
> previews, QA and the results download route. Offline: mock adapters only.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 19, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 20, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 21, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 22, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 23, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 24, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 25, via unique basename)
- `from scholarly_translation.core import document_state` -> [scholarly_translation/core/document_state.py](../../scholarly_translation/core/document_state.py.md) (line 222, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 27)

### Standard library

- `http` (lines 9)
- `json` (lines 3)
- `os` (lines 4)
- `pathlib` (lines 10)
- `re` (lines 5)
- `tempfile` (lines 6)
- `threading` (lines 7)
- `types` (lines 11)
- `unittest` (lines 8, 12)
- `urllib` (lines 13, 14)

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

- `CHAPTERS`
- `CROSS_MARK`
- `FILLER`
- `HEADER`
- `HEBREW`
- `KEEPER_MARK`
- `NAMES_MARK`

## Classes and functions

- **function `config_dict`** [L44-53]: `def config_dict(with_state_builder=False)`
- **function `keeper_json`** [L56-60]: `def keeper_json(chapter)`
- **class `LitNotebookTests(unittest.TestCase)`** [L63-419]
- **method `LitNotebookTests.setUpClass`** [L65-71]: `def setUpClass(cls)` decorators: @classmethod
- **method `LitNotebookTests.tearDownClass`** [L74-75]: `def tearDownClass(cls)` decorators: @classmethod
- **method `LitNotebookTests.setUp`** [L77-84]: `def setUp(self)`
- **method `LitNotebookTests.job`** [L86-88]: `def job(self, quality='fast', profile='literary')`
- **method `LitNotebookTests.factory`** [L90-122]: `def factory(self, keeper_text=None, pause_after_translation=None)`
- **method `LitNotebookTests.execute`** [L124-127]: `def execute(self, job, factory)`
- **method `LitNotebookTests.kinds`** [L129-130]: `def kinds(self)`
- **method `LitNotebookTests.prompts`** [L132-133]: `def prompts(self, kind)`
- **test `LitNotebookTests.test_fast_mode_runs_translator_then_keeper_per_chapter`** [L136-146]: `def test_fast_mode_runs_translator_then_keeper_per_chapter(self)`
- **test `LitNotebookTests.test_chapter_two_translation_sees_notebook_summary_and_previous_passage`** [L149-162]: `def test_chapter_two_translation_sees_notebook_summary_and_previous_passage(self)`
- **test `LitNotebookTests.test_checked_qa_follows_the_chapters_before_not_its_own_draft`** [L165-175]: `def test_checked_qa_follows_the_chapters_before_not_its_own_draft(self)`
- **test `LitNotebookTests.test_later_batch_sees_the_end_of_the_chapter_so_far`** [L177-186]: `def test_later_batch_sees_the_end_of_the_chapter_so_far(self)`
- **test `LitNotebookTests.test_garbage_keeper_output_degrades_with_visible_note`** [L189-195]: `def test_garbage_keeper_output_degrades_with_visible_note(self)`
- **test `LitNotebookTests.test_pause_before_keeper_resumes_without_resending_translation_and_same_keeper_prompt`** [L198-214]: `def test_pause_before_keeper_resumes_without_resending_translation_and_same_keeper_prompt(self)`
- **test `LitNotebookTests.test_legacy_job_keeps_document_state_and_makes_no_keeper_calls`** [L217-233]: `def test_legacy_job_keeps_document_state_and_makes_no_keeper_calls(self)`
- **test `LitNotebookTests.test_preview_includes_keeper_cost_in_every_mode`** [L236-251]: `def test_preview_includes_keeper_cost_in_every_mode(self)`
- **test `LitNotebookTests.test_keeper_role_prefers_state_builder_then_qa_then_translator`** [L253-259]: `def test_keeper_role_prefers_state_builder_then_qa_then_translator(self)`
- **test `LitNotebookTests.test_oversized_chapter_sends_bounded_keeper_prompt`** [L261-271]: `def test_oversized_chapter_sends_bounded_keeper_prompt(self)`
- **test `LitNotebookTests.test_bridge_is_bounded_and_starts_at_a_boundary`** [L273-278]: `def test_bridge_is_bounded_and_starts_at_a_boundary(self)`
- **test `LitNotebookTests.test_literary_risk_triggers_reach_unit_review_in_checked_mode`** [L281-288]: `def test_literary_risk_triggers_reach_unit_review_in_checked_mode(self)`
- **test `LitNotebookTests.test_keeper_reads_chapter_from_the_cached_translation_prefix`** [L291-306]: `def test_keeper_reads_chapter_from_the_cached_translation_prefix(self)`
- **test `LitNotebookTests.test_format_repairs_are_counted_once_per_accepted_answer`** [L308-323]: `def test_format_repairs_are_counted_once_per_accepted_answer(self)`
- **test `LitNotebookTests.test_checked_reviews_every_unit_but_short_headings_with_notebook_entries`** [L325-337]: `def test_checked_reviews_every_unit_but_short_headings_with_notebook_entries(self)`
- **test `LitNotebookTests.test_qa_corrects_automatically_only_consistency_and_continuity`** [L339-346]: `def test_qa_corrects_automatically_only_consistency_and_continuity(self)`
- **test `LitNotebookTests.test_unit_review_issue_belongs_to_the_reviewed_unit`** [L348-356]: `def test_unit_review_issue_belongs_to_the_reviewed_unit(self)`
- **test `LitNotebookTests.test_short_japanese_sentences_are_reviewed`** [L358-361]: `def test_short_japanese_sentences_are_reviewed(self)`
- **test `LitNotebookTests.test_proper_names_are_kept_once_and_never_trigger_review`** [L363-372]: `def test_proper_names_are_kept_once_and_never_trigger_review(self)`
- **test `LitNotebookTests.test_notebook_markdown_download_route`** [L375-419]: `def test_notebook_markdown_download_route(self)`

