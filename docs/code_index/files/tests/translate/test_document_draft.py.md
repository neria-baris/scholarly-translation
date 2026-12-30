# `tests/translate/test_document_draft.py`

- Source: [tests/translate/test_document_draft.py](../../../../../tests/translate/test_document_draft.py)
- Kind: python
- Lines: 526

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs, extract_structure, render_download, validate_settings` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import document_draft, job_blocks` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md), [scholarly_translation/translate/job_blocks.py](../../scholarly_translation/translate/job_blocks.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 17, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 18, via unique basename)
- `import pdf_fixture` -> [tests/pdf_fixture.py](../pdf_fixture.py.md) (line 20, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 81, via unique basename) (inside a function)
- `from scholarly_translation.translate.document_draft import _detect_language` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 422, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 10, 11)

### Standard library

- `json` (lines 1, 298, 366)
- `os` (lines 2)
- `pathlib` (lines 7)
- `tempfile` (lines 3)
- `threading` (lines 4)
- `time` (lines 5)
- `types` (lines 421)
- `unittest` (lines 6, 8, 80)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 21): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/translate/test_article_notes.py](test_article_notes.py.md) (line 27, import)

## Top-level constants

- `MOCK_MODEL_CONFIG`

## Classes and functions

- **function `_build_pdf`** [L24-34]: `def _build_pdf(path, pages_lines)`
- **function `make_simple_pdf`** [L37-41]: `def make_simple_pdf(path)`
- **class `FakeTranslationAdapter`** [L44-57] - Deterministic non-network stand-in for a configured translator role.
- **method `FakeTranslationAdapter.__init__`** [L47-49]: `def __init__(self, prefix='תרגום מדומה: ')`
- **method `FakeTranslationAdapter.generate`** [L51-57]: `def generate(self, prompt_text, model)`
- **class `JobFileDurabilityTests(unittest.TestCase)`** [L76-94]
- **test `JobFileDurabilityTests.test_job_file_is_flushed_to_disk_before_it_replaces_the_old_one`** [L77-94]: `def test_job_file_is_flushed_to_disk_before_it_replaces_the_old_one(self)`
- **class `DocumentDraftTests(unittest.TestCase)`** [L97-522]
- **method `DocumentDraftTests.setUp`** [L98-103]: `def setUp(self)`
- **method `DocumentDraftTests.make_adapter_factory`** [L105-110]: `def make_adapter_factory(self, translator=None, reviewer=None, chapter_qa=None)`
- **method `DocumentDraftTests.run_job`** [L112-125]: `def run_job(self, settings, manager=None, adapter_factory=None, paid_confirm=None)`
- **test `DocumentDraftTests.test_bad_settings_rejected`** [L129-138]: `def test_bad_settings_rejected(self)`
- **test `DocumentDraftTests.test_auto_is_the_default_and_requires_no_model_config`** [L140-143]: `def test_auto_is_the_default_and_requires_no_model_config(self)`
- **test `DocumentDraftTests.test_invalid_epub_upload_is_rejected_with_a_clear_message`** [L147-151]: `def test_invalid_epub_upload_is_rejected_with_a_clear_message(self)`
- **test `DocumentDraftTests.test_epub_fast_mode_auto_model_exports_valid_epub`** [L153-168]: `def test_epub_fast_mode_auto_model_exports_valid_epub(self)`
- **test `DocumentDraftTests.test_pdf_fast_mode_auto_model_exports_valid_pdf_with_no_review_calls`** [L172-180]: `def test_pdf_fast_mode_auto_model_exports_valid_pdf_with_no_review_calls(self)`
- **test `DocumentDraftTests.test_zero_extractable_text_raises_clear_error`** [L182-186]: `def test_zero_extractable_text_raises_clear_error(self)`
- **test `DocumentDraftTests.test_auto_mode_review_is_a_graceful_noop_not_a_crash`** [L190-194]: `def test_auto_mode_review_is_a_graceful_noop_not_a_crash(self)`
- **test `DocumentDraftTests.test_export_limitations_reach_job_record`** [L198-211]: `def test_export_limitations_reach_job_record(self)`
- **test `DocumentDraftTests.test_finished_job_recovers_after_restart_but_inflight_not_retried`** [L215-222]: `def test_finished_job_recovers_after_restart_but_inflight_not_retried(self)`
- **test `DocumentDraftTests.test_optional_review_versions_edits_without_approval_and_refuses_stale`** [L226-239]: `def test_optional_review_versions_edits_without_approval_and_refuses_stale(self)`
- **test `DocumentDraftTests.test_paid_job_requires_explicit_consent`** [L241-244]: `def test_paid_job_requires_explicit_consent(self)`
- **test `DocumentDraftTests.test_documents_wait_in_line_and_start_by_themselves`** [L246-275]: `def test_documents_wait_in_line_and_start_by_themselves(self)`
- **test `DocumentDraftTests.test_a_paused_document_leaves_the_line_and_rejoins_it`** [L277-286]: `def test_a_paused_document_leaves_the_line_and_rejoins_it(self)`
- **test `DocumentDraftTests.test_automation_defaults_to_false_and_is_boolean`** [L290-295]: `def test_automation_defaults_to_false_and_is_boolean(self)`
- **test `DocumentDraftTests.test_automation_fast_mode_end_to_end_batched_translation`** [L297-361]: `def test_automation_fast_mode_end_to_end_batched_translation(self)`
- **test `DocumentDraftTests.test_automation_disconnect_below_one_dollar_resumes_without_asking`** [L363-418]: `def test_automation_disconnect_below_one_dollar_resumes_without_asking(self)` - A dropped call (unknown usage, held < $1) is settled at its held amount and
- **test `DocumentDraftTests.test_language_detection_goes_by_share_not_by_a_few_words`** [L420-433]: `def test_language_detection_goes_by_share_not_by_a_few_words(self)`
- **test `DocumentDraftTests.test_permanent_delete_removes_the_uploaded_copies_too`** [L435-451]: `def test_permanent_delete_removes_the_uploaded_copies_too(self)`
- **test `DocumentDraftTests.test_job_file_waits_for_another_reader_to_let_go`** [L453-463]: `def test_job_file_waits_for_another_reader_to_let_go(self)`
- **test `DocumentDraftTests.test_plan_over_the_budget_asks_the_user_instead_of_ending`** [L465-473]: `def test_plan_over_the_budget_asks_the_user_instead_of_ending(self)`
- **test `DocumentDraftTests.test_pause_does_not_overwrite_a_job_that_just_finished`** [L475-490]: `def test_pause_does_not_overwrite_a_job_that_just_finished(self)`
- **test `DocumentDraftTests.test_pause_cancels_the_pending_automatic_resend`** [L492-503]: `def test_pause_cancels_the_pending_automatic_resend(self)`
- **test `DocumentDraftTests.test_automatic_resend_waits_for_a_pause_the_user_pressed`** [L505-522]: `def test_automatic_resend_waits_for_a_pause_the_user_pressed(self)`

