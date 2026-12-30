# `tests/translate/test_names_crossqa_integration.py`

- Source: [tests/translate/test_names_crossqa_integration.py](../../../../../tests/translate/test_names_crossqa_integration.py)
- Kind: python
- Lines: 439

## Module docstring

> NAMES-CROSSQA integration: name table before chapter 1, NAMES in every prompt, cross-chapter
> QA windows 1-8, 8-15 ... with the overlap chapter as the reference, automatic corrections,
> and preparing an existing book. Offline: mock adapters only.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 16, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 17, via unique basename)

### External (third-party)

- `tests` (lines 19, 20)

### Standard library

- `json` (lines 4)
- `pathlib` (lines 9)
- `re` (lines 5)
- `tempfile` (lines 6)
- `types` (lines 10)
- `unittest` (lines 7, 8)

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

- `CHAPTER_COUNT`
- `CORRECTION_MARK`
- `CROSS_MARK`
- `HEBREW`
- `KEEPER_MARK`
- `NAMES_MARK`
- `SHOWN`

## Classes and functions

- **function `chapter`** [L32-34]: `def chapter(i)`
- **class `NamesCrossQATests(unittest.TestCase)`** [L37-404]
- **method `NamesCrossQATests.setUpClass`** [L39-45]: `def setUpClass(cls)` decorators: @classmethod
- **method `NamesCrossQATests.tearDownClass`** [L48-49]: `def tearDownClass(cls)` decorators: @classmethod
- **method `NamesCrossQATests.setUp`** [L51-54]: `def setUp(self)`
- **method `NamesCrossQATests.job`** [L56-59]: `def job(self, quality='checked')`
- **method `NamesCrossQATests.factory`** [L61-112]: `def factory(self, names_text=None, cross_issue_window=1)`
- **method `NamesCrossQATests.execute`** [L114-117]: `def execute(self, job, factory)`
- **method `NamesCrossQATests.kinds`** [L119-120]: `def kinds(self)`
- **method `NamesCrossQATests.prompts`** [L122-123]: `def prompts(self, kind)`
- **method `NamesCrossQATests.chapter_units`** [L125-127]: `def chapter_units(self, job, index)`
- **test `NamesCrossQATests.test_name_table_is_built_first_and_reaches_every_role`** [L129-145]: `def test_name_table_is_built_first_and_reaches_every_role(self)`
- **test `NamesCrossQATests.test_windows_run_every_eight_chapters_with_the_overlap_chapter_as_reference`** [L147-173]: `def test_windows_run_every_eight_chapters_with_the_overlap_chapter_as_reference(self)`
- **test `NamesCrossQATests.test_resume_does_not_repeat_completed_windows`** [L175-180]: `def test_resume_does_not_repeat_completed_windows(self)`
- **test `NamesCrossQATests.test_resume_finishes_a_due_window_before_the_next_chapter`** [L182-197]: `def test_resume_finishes_a_due_window_before_the_next_chapter(self)`
- **method `NamesCrossQATests.reviewing`** [L199-220]: `def reviewing(self, recheck_severity)` - Unit reviews ask for WRONG -> RIGHT (MINOR); their recheck finds an issue in the new word.
- **test `NamesCrossQATests.test_correction_that_makes_things_worse_is_undone`** [L222-234]: `def test_correction_that_makes_things_worse_is_undone(self)`
- **test `NamesCrossQATests.test_notebook_learns_the_corrected_chapter`** [L236-241]: `def test_notebook_learns_the_corrected_chapter(self)`
- **test `NamesCrossQATests.test_human_edit_is_never_undone`** [L243-248]: `def test_human_edit_is_never_undone(self)`
- **test `NamesCrossQATests.test_fast_quality_builds_the_table_but_runs_no_cross_qa`** [L250-254]: `def test_fast_quality_builds_the_table_but_runs_no_cross_qa(self)`
- **test `NamesCrossQATests.test_broken_name_table_answer_is_skipped_with_a_note`** [L256-262]: `def test_broken_name_table_answer_is_skipped_with_a_note(self)`
- **test `NamesCrossQATests.test_existing_book_is_prepared_then_reviewed_on_resume`** [L264-281]: `def test_existing_book_is_prepared_then_reviewed_on_resume(self)`
- **test `NamesCrossQATests.test_name_table_reads_the_original_book_in_chunks`** [L283-295]: `def test_name_table_reads_the_original_book_in_chunks(self)`
- **test `NamesCrossQATests.test_failed_chunk_keeps_names_and_resume_continues_with_the_next_chunk`** [L297-312]: `def test_failed_chunk_keeps_names_and_resume_continues_with_the_next_chunk(self)`
- **test `NamesCrossQATests.test_completed_check_can_run_again`** [L314-325]: `def test_completed_check_can_run_again(self)`
- **test `NamesCrossQATests.test_pause_between_correction_and_recheck_still_rechecks`** [L327-346]: `def test_pause_between_correction_and_recheck_still_rechecks(self)`
- **test `NamesCrossQATests.test_human_edited_unit_is_reported_not_corrected`** [L348-360]: `def test_human_edited_unit_is_reported_not_corrected(self)`
- **test `NamesCrossQATests.test_enable_refuses_fast_and_non_notebook_jobs`** [L362-369]: `def test_enable_refuses_fast_and_non_notebook_jobs(self)`
- **test `NamesCrossQATests.test_successful_keeper_retires_its_chapter_failure_note`** [L371-374]: `def test_successful_keeper_retires_its_chapter_failure_note(self)`
- **test `NamesCrossQATests.test_first_chunk_sets_the_book_voice`** [L376-394]: `def test_first_chunk_sets_the_book_voice(self)`
- **test `NamesCrossQATests.test_broken_voice_changes_nothing_else`** [L396-404]: `def test_broken_voice_changes_nothing_else(self)`
- **class `LongChapterQATests(NamesCrossQATests)`** [L407-431] - A chapter that only fits the reviewer in parts is reviewed in parts, not stopped after paying.
- **method `LongChapterQATests.setUpClass`** [L411-418]: `def setUpClass(cls)` decorators: @classmethod
- **test `LongChapterQATests.test_chapter_review_is_split_to_fit_the_real_prompt`** [L420-431]: `def test_chapter_review_is_split_to_fit_the_real_prompt(self)`

