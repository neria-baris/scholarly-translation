# `tests/translate/test_names_crossqa_integration.py`

- Source: [tests/translate/test_names_crossqa_integration.py](../../../../../tests/translate/test_names_crossqa_integration.py)
- Kind: python
- Lines: 491

## Module docstring

> NAMES-CROSSQA integration: name table before chapter 1, NAMES in every prompt, cross-chapter
> QA windows 1-8, 8-15 ... with the overlap chapter as the reference, automatic corrections,
> and preparing an existing book. Offline: mock adapters only.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import term_correction` -> [scholarly_translation/translate/term_correction.py](../../scholarly_translation/translate/term_correction.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 17, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 18, via unique basename)

### External (third-party)

- `tests` (lines 20, 21)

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

- **function `chapter`** [L33-35]: `def chapter(i)`
- **class `NamesCrossQATests(unittest.TestCase)`** [L38-456]
- **method `NamesCrossQATests.setUpClass`** [L40-46]: `def setUpClass(cls)` decorators: @classmethod
- **method `NamesCrossQATests.tearDownClass`** [L49-50]: `def tearDownClass(cls)` decorators: @classmethod
- **method `NamesCrossQATests.setUp`** [L52-59]: `def setUp(self)`
- **method `NamesCrossQATests.job`** [L61-64]: `def job(self, quality='checked')`
- **method `NamesCrossQATests.factory`** [L66-117]: `def factory(self, names_text=None, cross_issue_window=1)`
- **method `NamesCrossQATests.execute`** [L119-122]: `def execute(self, job, factory)`
- **method `NamesCrossQATests.kinds`** [L124-125]: `def kinds(self)`
- **method `NamesCrossQATests.prompts`** [L127-128]: `def prompts(self, kind)`
- **method `NamesCrossQATests.chapter_units`** [L130-132]: `def chapter_units(self, job, index)`
- **test `NamesCrossQATests.test_name_table_is_built_first_and_reaches_every_role`** [L134-150]: `def test_name_table_is_built_first_and_reaches_every_role(self)`
- **test `NamesCrossQATests.test_windows_run_every_eight_chapters_with_the_overlap_chapter_as_reference`** [L152-178]: `def test_windows_run_every_eight_chapters_with_the_overlap_chapter_as_reference(self)`
- **test `NamesCrossQATests.test_no_review_makes_a_short_name_the_full_one`** [L180-194]: `def test_no_review_makes_a_short_name_the_full_one(self)`
- **test `NamesCrossQATests.test_resume_does_not_repeat_completed_windows`** [L196-201]: `def test_resume_does_not_repeat_completed_windows(self)`
- **test `NamesCrossQATests.test_resume_finishes_a_due_window_before_the_next_chapter`** [L203-218]: `def test_resume_finishes_a_due_window_before_the_next_chapter(self)`
- **method `NamesCrossQATests.reviewing`** [L220-241]: `def reviewing(self, recheck_severity)` - Unit reviews ask for WRONG -> RIGHT (MINOR); their recheck finds an issue in the new word.
- **test `NamesCrossQATests.test_correction_that_makes_things_worse_is_undone`** [L243-255]: `def test_correction_that_makes_things_worse_is_undone(self)`
- **test `NamesCrossQATests.test_notebook_learns_the_corrected_chapter`** [L257-262]: `def test_notebook_learns_the_corrected_chapter(self)`
- **test `NamesCrossQATests.test_human_edit_is_never_undone`** [L264-269]: `def test_human_edit_is_never_undone(self)`
- **test `NamesCrossQATests.test_text_is_cleaned_and_a_typing_defect_is_sent_for_correction`** [L271-281]: `def test_text_is_cleaned_and_a_typing_defect_is_sent_for_correction(self)`
- **test `NamesCrossQATests.test_corrected_term_is_sent_once_per_unit_on_resume`** [L283-300]: `def test_corrected_term_is_sent_once_per_unit_on_resume(self)`
- **test `NamesCrossQATests.test_fast_quality_builds_the_table_but_runs_no_cross_qa`** [L302-306]: `def test_fast_quality_builds_the_table_but_runs_no_cross_qa(self)`
- **test `NamesCrossQATests.test_broken_name_table_answer_is_skipped_with_a_note`** [L308-314]: `def test_broken_name_table_answer_is_skipped_with_a_note(self)`
- **test `NamesCrossQATests.test_existing_book_is_prepared_then_reviewed_on_resume`** [L316-333]: `def test_existing_book_is_prepared_then_reviewed_on_resume(self)`
- **test `NamesCrossQATests.test_name_table_reads_the_original_book_in_chunks`** [L335-347]: `def test_name_table_reads_the_original_book_in_chunks(self)`
- **test `NamesCrossQATests.test_failed_chunk_keeps_names_and_resume_continues_with_the_next_chunk`** [L349-364]: `def test_failed_chunk_keeps_names_and_resume_continues_with_the_next_chunk(self)`
- **test `NamesCrossQATests.test_completed_check_can_run_again`** [L366-377]: `def test_completed_check_can_run_again(self)`
- **test `NamesCrossQATests.test_pause_between_correction_and_recheck_still_rechecks`** [L379-398]: `def test_pause_between_correction_and_recheck_still_rechecks(self)`
- **test `NamesCrossQATests.test_human_edited_unit_is_reported_not_corrected`** [L400-412]: `def test_human_edited_unit_is_reported_not_corrected(self)`
- **test `NamesCrossQATests.test_enable_refuses_fast_and_non_notebook_jobs`** [L414-421]: `def test_enable_refuses_fast_and_non_notebook_jobs(self)`
- **test `NamesCrossQATests.test_successful_keeper_retires_its_chapter_failure_note`** [L423-426]: `def test_successful_keeper_retires_its_chapter_failure_note(self)`
- **test `NamesCrossQATests.test_first_chunk_sets_the_book_voice`** [L428-446]: `def test_first_chunk_sets_the_book_voice(self)`
- **test `NamesCrossQATests.test_broken_voice_changes_nothing_else`** [L448-456]: `def test_broken_voice_changes_nothing_else(self)`
- **class `LongChapterQATests(NamesCrossQATests)`** [L459-483] - A chapter that only fits the reviewer in parts is reviewed in parts, not stopped after paying.
- **method `LongChapterQATests.setUpClass`** [L463-470]: `def setUpClass(cls)` decorators: @classmethod
- **test `LongChapterQATests.test_chapter_review_is_split_to_fit_the_real_prompt`** [L472-483]: `def test_chapter_review_is_split_to_fit_the_real_prompt(self)`

