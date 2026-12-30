# `tests/translate/test_pipeline_recovery_contract.py`

- Source: [tests/translate/test_pipeline_recovery_contract.py](../../../../../tests/translate/test_pipeline_recovery_contract.py)
- Kind: python
- Lines: 442

## Module docstring

> Offline crash, budget and pause acceptance tests for the real chapter engine.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentJobs, extract_structure` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 14, via unique basename)
- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter, CacheablePrompt, OpenAIConfigurationError, OpenAITextGenerationAdapter, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.catalog import estimate_cost` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 19, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 20, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, PersistentBudget, RuntimeCache` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 21, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 22, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 23, via unique basename)

### External (third-party)

- `reportlab` (lines 10)

### Standard library

- `json` (lines 2)
- `pathlib` (lines 6)
- `re` (lines 3)
- `tempfile` (lines 4)
- `types` (lines 7)
- `unittest` (lines 5, 8)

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

- **function `configuration`** [L26-36]: `def configuration(writer='writer', context=100000)`
- **function `result`** [L39-40]: `def result(text, model)`
- **class `PipelineRecoveryAcceptanceTests(unittest.TestCase)`** [L43-376]
- **method `PipelineRecoveryAcceptanceTests.setUp`** [L44-51]: `def setUp(self)`
- **method `PipelineRecoveryAcceptanceTests.control`** [L53-61]: `def control(self, store, journal, factory, **overrides)`
- **method `PipelineRecoveryAcceptanceTests.factory`** [L63-67]: `def factory(self, role, descriptor)`
- **test `PipelineRecoveryAcceptanceTests.test_resume_after_a_saved_answer_does_not_charge_the_worst_case`** [L69-84]: `def test_resume_after_a_saved_answer_does_not_charge_the_worst_case(self)`
- **test `PipelineRecoveryAcceptanceTests.test_one_corrected_unit_may_come_without_the_array`** [L86-88]: `def test_one_corrected_unit_may_come_without_the_array(self)`
- **test `PipelineRecoveryAcceptanceTests.test_the_journal_keeps_who_served_the_call`** [L90-98]: `def test_the_journal_keeps_who_served_the_call(self)`
- **test `PipelineRecoveryAcceptanceTests.test_received_raw_survives_accounting_crash_and_settles_original_event_once`** [L100-125]: `def test_received_raw_survives_accounting_crash_and_settles_original_event_once(self)`
- **test `PipelineRecoveryAcceptanceTests.test_unknown_dispatch_blocks_same_and_different_new_steps`** [L127-141]: `def test_unknown_dispatch_blocks_same_and_different_new_steps(self)`
- **test `PipelineRecoveryAcceptanceTests.test_failed_validation_revalidates_preserved_raw_without_resend`** [L143-159]: `def test_failed_validation_revalidates_preserved_raw_without_resend(self)`
- **test `PipelineRecoveryAcceptanceTests.test_failed_provider_outcome_is_never_revalidated`** [L161-173]: `def test_failed_provider_outcome_is_never_revalidated(self)`
- **test `PipelineRecoveryAcceptanceTests.test_protected_tail_rejection_never_dispatches_or_consumes_call_limit`** [L175-181]: `def test_protected_tail_rejection_never_dispatches_or_consumes_call_limit(self)`
- **test `PipelineRecoveryAcceptanceTests.test_proven_local_missing_key_is_retryable_without_duplicate_paid_call`** [L183-192]: `def test_proven_local_missing_key_is_retryable_without_duplicate_paid_call(self)`
- **test `PipelineRecoveryAcceptanceTests.test_changed_provider_binding_does_not_replay_prior_provider_result`** [L194-200]: `def test_changed_provider_binding_does_not_replay_prior_provider_result(self)`
- **method `PipelineRecoveryAcceptanceTests.document_fixture`** [L202-213]: `def document_fixture(self, quality='checked', pages=1)`
- **method `PipelineRecoveryAcceptanceTests.document_factory`** [L215-238]: `def document_factory(self, pause_at=None, revise=False, qa_text=None)`
- **method `PipelineRecoveryAcceptanceTests.execute`** [L240-244]: `def execute(self, job, structure, factory)`
- **method `PipelineRecoveryAcceptanceTests.resume_journal`** [L246-248]: `def resume_journal(self)`
- **test `PipelineRecoveryAcceptanceTests.test_checked_execution_passes_resolved_caps_and_prices_alias_provider_types`** [L250-271]: `def test_checked_execution_passes_resolved_caps_and_prices_alias_provider_types(self)`
- **test `PipelineRecoveryAcceptanceTests.test_untranslatable_unit_passes_through_without_review`** [L273-308]: `def test_untranslatable_unit_passes_through_without_review(self)`
- **test `PipelineRecoveryAcceptanceTests.test_provider_usage_excludes_verified_local_cache_hit`** [L310-325]: `def test_provider_usage_excludes_verified_local_cache_hit(self)`
- **test `PipelineRecoveryAcceptanceTests.test_malformed_chapter_qa_is_visible_as_draft_with_exceptions`** [L327-332]: `def test_malformed_chapter_qa_is_visible_as_draft_with_exceptions(self)`
- **test `PipelineRecoveryAcceptanceTests.test_nonpassing_minor_chapter_qa_is_visible_as_draft_with_exceptions`** [L334-341]: `def test_nonpassing_minor_chapter_qa_is_visible_as_draft_with_exceptions(self)`
- **test `PipelineRecoveryAcceptanceTests.test_pause_after_translation_resumes_without_translator_resend`** [L343-353]: `def test_pause_after_translation_resumes_without_translator_resend(self)`
- **test `PipelineRecoveryAcceptanceTests.test_pause_after_correction_resumes_only_pending_recheck`** [L355-367]: `def test_pause_after_correction_resumes_only_pending_recheck(self)`
- **test `PipelineRecoveryAcceptanceTests.test_source_prefix_remains_stable_across_target_batches`** [L369-376]: `def test_source_prefix_remains_stable_across_target_batches(self)`
- **class `FakeStream`** [L379-398]
- **method `FakeStream.__init__`** [L380-383]: `def __init__(self, final)`
- **method `FakeStream.__enter__`** [L385-386]: `def __enter__(self)`
- **method `FakeStream.__exit__`** [L388-389]: `def __exit__(self, *_)`
- **method `FakeStream.__iter__`** [L391-392]: `def __iter__(self)`
- **method `FakeStream.get_final_response`** [L394-396]: `def get_final_response(self)`
- **class `StreamingCapacityAcceptanceTests(unittest.TestCase)`** [L401-438]
- **method `StreamingCapacityAcceptanceTests.clients`** [L402-416]: `def clients(self)`
- **test `StreamingCapacityAcceptanceTests.test_large_generation_preserves_final_complete_text_and_cache_usage`** [L418-427]: `def test_large_generation_preserves_final_complete_text_and_cache_usage(self)`
- **test `StreamingCapacityAcceptanceTests.test_stream_wall_deadline_closes_stream_and_marks_unknown_usage`** [L429-438]: `def test_stream_wall_deadline_closes_stream_and_marks_unknown_usage(self)`

