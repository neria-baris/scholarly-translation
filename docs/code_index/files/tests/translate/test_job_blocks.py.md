# `tests/translate/test_job_blocks.py`

- Source: [tests/translate/test_job_blocks.py](../../../../../tests/translate/test_job_blocks.py)
- Kind: python
- Lines: 436

## Module docstring

> BLOCK-DECISIONS: user-decided budget/stop blocks (audit/contracts/user_decided_blocks.md).

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 9, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate import job_blocks` -> [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 11, via unique basename)
- `from scholarly_translation.models.adapter import CacheablePrompt, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 13, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 15, via unique basename)

### External (third-party)

- `tests` (lines 17)

### Standard library

- `json` (lines 2)
- `pathlib` (lines 5)
- `tempfile` (lines 3)
- `types` (lines 6)
- `unittest` (lines 4, 7)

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

- `JOB`

## Classes and functions

- **function `raw`** [L22-23]: `def raw(status='completed', text='{"target":"עברית"}', output=10)`
- **class `JobBlocksTests(unittest.TestCase)`** [L26-432]
- **method `JobBlocksTests.setUp`** [L27-43]: `def setUp(self)`
- **method `JobBlocksTests.call`** [L45-54]: `def call(self, response, stage='chapter-translate', role='translator', cap=1000, max_calls=20, hard=1.0, prompt='p', deps=None)`
- **method `JobBlocksTests.fail`** [L56-58]: `def fail(self, response, **kwargs)`
- **test `JobBlocksTests.test_a_failed_optional_step_is_not_blamed_for_another_stop`** [L60-64]: `def test_a_failed_optional_step_is_not_blamed_for_another_stop(self)`
- **test `JobBlocksTests.test_user_settle_known_usage_charges_observed_and_resume_clears_stop`** [L68-84]: `def test_user_settle_known_usage_charges_observed_and_resume_clears_stop(self)`
- **test `JobBlocksTests.test_unknown_usage_settles_at_held_worst_case`** [L86-91]: `def test_unknown_usage_settles_at_held_worst_case(self)`
- **test `JobBlocksTests.test_limits_only_increase`** [L93-101]: `def test_limits_only_increase(self)`
- **test `JobBlocksTests.test_truncated_notebook_offers_cap_story_and_skip_then_raise_reruns_keeper`** [L105-117]: `def test_truncated_notebook_offers_cap_story_and_skip_then_raise_reruns_keeper(self)`
- **test `JobBlocksTests.test_shorten_notebook_changes_prompt_word_limit`** [L119-125]: `def test_shorten_notebook_changes_prompt_word_limit(self)`
- **test `JobBlocksTests.test_failed_translation_accept_and_retry_resends_same_step_once`** [L127-136]: `def test_failed_translation_accept_and_retry_resends_same_step_once(self)`
- **test `JobBlocksTests.test_saved_completed_response_can_be_rechecked_without_resend`** [L138-154]: `def test_saved_completed_response_can_be_rechecked_without_resend(self)`
- **test `JobBlocksTests.test_reuse_not_offered_when_current_code_already_rejected_the_answer`** [L156-176]: `def test_reuse_not_offered_when_current_code_already_rejected_the_answer(self)`
- **test `JobBlocksTests.test_block_shows_the_step_that_stopped_the_run_and_resets_only_it`** [L178-209]: `def test_block_shows_the_step_that_stopped_the_run_and_resets_only_it(self)`
- **test `JobBlocksTests.test_resend_after_failed_validation_reaches_provider_not_cache`** [L211-227]: `def test_resend_after_failed_validation_reaches_provider_not_cache(self)`
- **test `JobBlocksTests.test_an_answer_that_failed_its_checks_is_asked_for_again_automatically`** [L229-247]: `def test_an_answer_that_failed_its_checks_is_asked_for_again_automatically(self)`
- **test `JobBlocksTests.test_unknown_outcome_retry_after_worst_case_acceptance`** [L249-255]: `def test_unknown_outcome_retry_after_worst_case_acceptance(self)`
- **test `JobBlocksTests.test_unknown_outcome_below_one_dollar_is_accepted_automatically`** [L257-266]: `def test_unknown_outcome_below_one_dollar_is_accepted_automatically(self)`
- **test `JobBlocksTests.test_unknown_outcome_at_or_above_one_dollar_asks_the_user`** [L268-272]: `def test_unknown_outcome_at_or_above_one_dollar_asks_the_user(self)`
- **test `JobBlocksTests.test_known_cost_failure_below_one_dollar_is_retried_automatically`** [L274-284]: `def test_known_cost_failure_below_one_dollar_is_retried_automatically(self)`
- **test `JobBlocksTests.test_known_cost_failure_row_has_the_same_count_backstop`** [L286-293]: `def test_known_cost_failure_row_has_the_same_count_backstop(self)`
- **test `JobBlocksTests.test_truncated_notebook_still_asks_the_user`** [L295-299]: `def test_truncated_notebook_still_asks_the_user(self)`
- **method `JobBlocksTests.auto_retry`** [L301-304]: `def auto_retry(self)`
- **test `JobBlocksTests.test_repeated_unknown_outcome_continues_while_row_total_stays_below_limit`** [L306-318]: `def test_repeated_unknown_outcome_continues_while_row_total_stays_below_limit(self)`
- **test `JobBlocksTests.test_unknown_outcome_row_has_a_count_backstop`** [L320-326]: `def test_unknown_outcome_row_has_a_count_backstop(self)`
- **test `JobBlocksTests.test_calls_that_failed_together_do_not_start_a_new_row`** [L328-333]: `def test_calls_that_failed_together_do_not_start_a_new_row(self)`
- **test `JobBlocksTests.test_a_tiny_budget_is_offered_a_higher_one`** [L335-338]: `def test_a_tiny_budget_is_offered_a_higher_one(self)`
- **test `JobBlocksTests.test_automatic_retries_wait_longer_each_time_in_a_row`** [L340-346]: `def test_automatic_retries_wait_longer_each_time_in_a_row(self)`
- **method `JobBlocksTests.keeper_stuck`** [L348-349]: `def keeper_stuck(self, response, chapter, **kwargs)`
- **test `JobBlocksTests.test_unknown_keeper_retry_reopens_uncompleted_chapter_only`** [L351-358]: `def test_unknown_keeper_retry_reopens_uncompleted_chapter_only(self)`
- **test `JobBlocksTests.test_unknown_keeper_retry_keeps_completed_chapter`** [L360-365]: `def test_unknown_keeper_retry_keeps_completed_chapter(self)`
- **test `JobBlocksTests.test_failed_keeper_accept_and_retry_reopens_chapter`** [L367-373]: `def test_failed_keeper_accept_and_retry_reopens_chapter(self)`
- **test `JobBlocksTests.test_name_table_skipped_becomes_pending_on_retry`** [L375-379]: `def test_name_table_skipped_becomes_pending_on_retry(self)`
- **test `JobBlocksTests.test_cross_qa_skipped_window_popped_completed_window_kept`** [L381-385]: `def test_cross_qa_skipped_window_popped_completed_window_kept(self)`
- **test `JobBlocksTests.test_raise_cap_reopens_unknown_keeper_step`** [L387-391]: `def test_raise_cap_reopens_unknown_keeper_step(self)`
- **test `JobBlocksTests.test_skip_notebook_after_unknown_outcome_unblocks_other_calls`** [L393-398]: `def test_skip_notebook_after_unknown_outcome_unblocks_other_calls(self)`
- **test `JobBlocksTests.test_call_limit_and_budget_limit_raise_settings_and_store`** [L400-414]: `def test_call_limit_and_budget_limit_raise_settings_and_store(self)`
- **test `JobBlocksTests.test_unoffered_option_and_unblocked_job_are_refused`** [L416-422]: `def test_unoffered_option_and_unblocked_job_are_refused(self)`
- **test `JobBlocksTests.test_keeper_cap_override_is_bounded_by_role`** [L424-427]: `def test_keeper_cap_override_is_bounded_by_role(self)`
- **test `JobBlocksTests.test_reasoning_role_gets_room_for_the_notebook_answer`** [L429-432]: `def test_reasoning_role_gets_room_for_the_notebook_answer(self)`

