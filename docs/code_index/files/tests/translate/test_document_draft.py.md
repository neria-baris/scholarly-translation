# `tests/translate/test_document_draft.py`

- Source: [tests/translate/test_document_draft.py](../../../../../tests/translate/test_document_draft.py)
- Kind: python
- Lines: 813

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs, extract_structure, render_download, validate_settings` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate import job_blocks` -> [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate.translation_profiles import style_profile_text` -> [scholarly_translation/translate/translation_profiles.py](../../scholarly_translation/translate/translation_profiles.py.md) (line 17, via unique basename)
- `import pdf_fixture` -> [tests/pdf_fixture.py](../pdf_fixture.py.md) (line 19, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 114, via unique basename) (inside a function)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 406, via unique basename) (inside a function)
- `from scholarly_translation.translate.document_draft import _detect_language` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 561, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 8, 9)

### Standard library

- `json` (lines 1, 437, 505)
- `pathlib` (lines 5)
- `tempfile` (lines 2)
- `time` (lines 3)
- `types` (lines 560)
- `unittest` (lines 4, 6, 113)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 20): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/translate/test_article_notes.py](test_article_notes.py.md) (line 27, import)

## Top-level constants

- `MOCK_MODEL_CONFIG`

## Classes and functions

- **function `_build_pdf`** [L23-33]: `def _build_pdf(path, pages_lines)`
- **function `make_simple_pdf`** [L36-40]: `def make_simple_pdf(path)`
- **function `make_chaptered_pdf`** [L43-47]: `def make_chaptered_pdf(path)`
- **class `FakeTranslationAdapter`** [L50-63] - Deterministic non-network stand-in for a configured translator role.
- **method `FakeTranslationAdapter.__init__`** [L53-55]: `def __init__(self, prefix='תרגום מדומה: ')`
- **method `FakeTranslationAdapter.generate`** [L57-63]: `def generate(self, prompt_text, model)`
- **class `FakeReviewAdapter`** [L66-76]
- **method `FakeReviewAdapter.__init__`** [L67-69]: `def __init__(self, verdict_text='VERDICT: PASS\nISSUES: none')`
- **method `FakeReviewAdapter.generate`** [L71-76]: `def generate(self, prompt_text, model)`
- **class `FakeChapterQAAdapter`** [L79-90]
- **method `FakeChapterQAAdapter.__init__`** [L80-81]: `def __init__(self)`
- **method `FakeChapterQAAdapter.generate`** [L83-90]: `def generate(self, prompt_text, model)`
- **class `JobFileDurabilityTests(unittest.TestCase)`** [L109-127]
- **test `JobFileDurabilityTests.test_job_file_is_flushed_to_disk_before_it_replaces_the_old_one`** [L110-127]: `def test_job_file_is_flushed_to_disk_before_it_replaces_the_old_one(self)`
- **class `DocumentDraftTests(unittest.TestCase)`** [L130-633]
- **method `DocumentDraftTests.setUp`** [L131-136]: `def setUp(self)`
- **method `DocumentDraftTests.make_adapter_factory`** [L138-143]: `def make_adapter_factory(self, translator=None, reviewer=None, chapter_qa=None)`
- **method `DocumentDraftTests.run_job`** [L145-158]: `def run_job(self, settings, manager=None, adapter_factory=None, paid_confirm=None)`
- **test `DocumentDraftTests.test_bad_settings_rejected`** [L162-171]: `def test_bad_settings_rejected(self)`
- **test `DocumentDraftTests.test_auto_is_the_default_and_requires_no_model_config`** [L173-176]: `def test_auto_is_the_default_and_requires_no_model_config(self)`
- **test `DocumentDraftTests.test_invalid_epub_upload_is_rejected_with_a_clear_message`** [L180-184]: `def test_invalid_epub_upload_is_rejected_with_a_clear_message(self)`
- **test `DocumentDraftTests.test_epub_fast_mode_auto_model_exports_valid_epub`** [L186-201]: `def test_epub_fast_mode_auto_model_exports_valid_epub(self)`
- **test `DocumentDraftTests.test_epub_configured_mode_end_to_end_with_chapter_qa_and_state`** [L203-227]: `def test_epub_configured_mode_end_to_end_with_chapter_qa_and_state(self)`
- **test `DocumentDraftTests.test_pdf_fast_mode_auto_model_exports_valid_pdf_with_no_review_calls`** [L231-239]: `def test_pdf_fast_mode_auto_model_exports_valid_pdf_with_no_review_calls(self)`
- **test `DocumentDraftTests.test_zero_extractable_text_raises_clear_error`** [L241-245]: `def test_zero_extractable_text_raises_clear_error(self)`
- **test `DocumentDraftTests.test_profile_choice_reaches_translation_request_prompt`** [L249-260]: `def test_profile_choice_reaches_translation_request_prompt(self)`
- **test `DocumentDraftTests.test_fast_mode_calls_no_review_adapter_at_all`** [L264-273]: `def test_fast_mode_calls_no_review_adapter_at_all(self)`
- **test `DocumentDraftTests.test_thorough_mode_reviews_every_unit_and_runs_chapter_qa`** [L275-285]: `def test_thorough_mode_reviews_every_unit_and_runs_chapter_qa(self)`
- **test `DocumentDraftTests.test_checked_mode_triggers_chapter_qa_after_chapter_assembled`** [L287-304]: `def test_checked_mode_triggers_chapter_qa_after_chapter_assembled(self)`
- **test `DocumentDraftTests.test_role_not_configured_skips_gracefully_with_a_note`** [L306-315]: `def test_role_not_configured_skips_gracefully_with_a_note(self)`
- **test `DocumentDraftTests.test_auto_mode_review_is_a_graceful_noop_not_a_crash`** [L319-323]: `def test_auto_mode_review_is_a_graceful_noop_not_a_crash(self)`
- **test `DocumentDraftTests.test_export_limitations_reach_job_record`** [L327-340]: `def test_export_limitations_reach_job_record(self)`
- **test `DocumentDraftTests.test_finished_job_recovers_after_restart_but_inflight_not_retried`** [L344-351]: `def test_finished_job_recovers_after_restart_but_inflight_not_retried(self)`
- **test `DocumentDraftTests.test_optional_review_versions_edits_without_approval_and_refuses_stale`** [L355-368]: `def test_optional_review_versions_edits_without_approval_and_refuses_stale(self)`
- **test `DocumentDraftTests.test_paid_job_requires_explicit_consent`** [L370-373]: `def test_paid_job_requires_explicit_consent(self)`
- **test `DocumentDraftTests.test_estimated_cost_usd_updates_as_the_job_progresses`** [L378-386]: `def test_estimated_cost_usd_updates_as_the_job_progresses(self)`
- **test `DocumentDraftTests.test_review_and_chapter_qa_calls_share_the_translation_budget_and_cache`** [L388-417]: `def test_review_and_chapter_qa_calls_share_the_translation_budget_and_cache(self)`
- **test `DocumentDraftTests.test_one_active_job_at_a_time`** [L419-426]: `def test_one_active_job_at_a_time(self)`
- **test `DocumentDraftTests.test_automation_defaults_to_false_and_is_boolean`** [L430-434]: `def test_automation_defaults_to_false_and_is_boolean(self)`
- **test `DocumentDraftTests.test_automation_fast_mode_end_to_end_batched_translation`** [L436-500]: `def test_automation_fast_mode_end_to_end_batched_translation(self)`
- **test `DocumentDraftTests.test_automation_disconnect_below_one_dollar_resumes_without_asking`** [L502-557]: `def test_automation_disconnect_below_one_dollar_resumes_without_asking(self)` - A dropped call (unknown usage, held < $1) is settled at its held amount and
- **test `DocumentDraftTests.test_language_detection_goes_by_share_not_by_a_few_words`** [L559-572]: `def test_language_detection_goes_by_share_not_by_a_few_words(self)`
- **test `DocumentDraftTests.test_permanent_delete_removes_the_uploaded_copies_too`** [L574-590]: `def test_permanent_delete_removes_the_uploaded_copies_too(self)`
- **test `DocumentDraftTests.test_pause_cancels_the_pending_automatic_resend`** [L592-603]: `def test_pause_cancels_the_pending_automatic_resend(self)`
- **test `DocumentDraftTests.test_automatic_resend_waits_for_a_pause_the_user_pressed`** [L605-622]: `def test_automatic_resend_waits_for_a_pause_the_user_pressed(self)`
- **test `DocumentDraftTests.test_automation_false_keeps_the_legacy_per_unit_path`** [L624-633]: `def test_automation_false_keeps_the_legacy_per_unit_path(self)`
- **class `_StatefulChapterQAAdapter`** [L636-653] - A FakeChapterQAAdapter stand-in that returns a different scripted
- **method `_StatefulChapterQAAdapter.__init__`** [L641-644]: `def __init__(self, responses)`
- **method `_StatefulChapterQAAdapter.generate`** [L646-653]: `def generate(self, prompt_text, model)`
- **class `ChapterQAPersistentStateTests(unittest.TestCase)`** [L656-809] - End-to-end coverage of the 2026-10-05 addendum's ten required test
- **method `ChapterQAPersistentStateTests.setUp`** [L662-665]: `def setUp(self)`
- **method `ChapterQAPersistentStateTests.make_adapter_factory`** [L667-672]: `def make_adapter_factory(self, translator=None, reviewer=None, chapter_qa=None)`
- **method `ChapterQAPersistentStateTests._run_two_chapter_job`** [L687-707]: `def _run_two_chapter_job(self, quality='checked')`
- **test `ChapterQAPersistentStateTests.test_01_terminology_choice_carries_into_the_next_chapter`** [L709-719]: `def test_01_terminology_choice_carries_into_the_next_chapter(self)`
- **test `ChapterQAPersistentStateTests.test_02_literary_character_register_persists_the_same_way`** [L721-726]: `def test_02_literary_character_register_persists_the_same_way(self)`
- **test `ChapterQAPersistentStateTests.test_03_chapter_qa_can_propose_a_state_update`** [L728-731]: `def test_03_chapter_qa_can_propose_a_state_update(self)`
- **test `ChapterQAPersistentStateTests.test_04_state_item_retains_source_provenance`** [L733-740]: `def test_04_state_item_retains_source_provenance(self)`
- **test `ChapterQAPersistentStateTests.test_05_unresolved_ambiguity_is_never_promoted_to_established`** [L742-746]: `def test_05_unresolved_ambiguity_is_never_promoted_to_established(self)`
- **test `ChapterQAPersistentStateTests.test_06_contradiction_with_existing_state_is_surfaced_not_overwritten`** [L748-760]: `def test_06_contradiction_with_existing_state_is_surfaced_not_overwritten(self)`
- **test `ChapterQAPersistentStateTests.test_07_each_translation_records_the_state_version_it_used`** [L762-768]: `def test_07_each_translation_records_the_state_version_it_used(self)`
- **test `ChapterQAPersistentStateTests.test_08_updating_state_does_not_rewrite_earlier_chapters_recorded_version`** [L770-776]: `def test_08_updating_state_does_not_rewrite_earlier_chapters_recorded_version(self)`
- **test `ChapterQAPersistentStateTests.test_09_the_next_chapter_receives_the_updated_state`** [L778-780]: `def test_09_the_next_chapter_receives_the_updated_state(self)`
- **test `ChapterQAPersistentStateTests.test_10_arbitrary_chapter_summary_category_is_not_accepted`** [L782-809]: `def test_10_arbitrary_chapter_summary_category_is_not_accepted(self)`

