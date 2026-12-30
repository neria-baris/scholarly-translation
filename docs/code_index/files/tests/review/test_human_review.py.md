# `tests/review/test_human_review.py`

- Source: [tests/review/test_human_review.py](../../../../../tests/review/test_human_review.py)
- Kind: python
- Lines: 497

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 11, via unique basename)
- `from scholarly_translation.review.human_review import HumanReviewRequestError, decision_template, export_bilingual_html, latest_decision, render_review_page, resolve_review_unit, run_human_review` -> [scholarly_translation/review/human_review.py](../../scholarly_translation/review/human_review.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.adapter import PRICING_VERSION, TextGenerationResult, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 21, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities, ProviderDefinition` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 22, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 23, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 24, via unique basename)
- `from scholarly_translation.review.semantic_review import build_semantic_review_request, run_semantic_review` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 25, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings, fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 26, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudget, build_translation_request` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 27, via unique basename)
- `from scholarly_translation.__main__ import cmd_human_review_decide, cmd_human_review_export, cmd_human_review_render` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 419, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 7, 8)

### Standard library

- `json` (lines 1, 417)
- `pathlib` (lines 4)
- `tempfile` (lines 2)
- `types` (lines 5)
- `unittest` (lines 3)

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

- **function `_human_decision`** [L30-34]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure_for_lines`** [L37-52]: `def _build_structure_for_lines(tmp_path, lines, language='en')`
- **function `_make_draft`** [L55-67]: `def _make_draft(structure, glossary, unit_id, draft_text, provider='mock', model='mock-translation-1', **model_kw)`
- **class `HumanReviewTestBase(unittest.TestCase)`** [L70-84]
- **method `HumanReviewTestBase.setUp`** [L71-73]: `def setUp(self)`
- **method `HumanReviewTestBase.tearDown`** [L75-76]: `def tearDown(self)`
- **method `HumanReviewTestBase._structure`** [L78-79]: `def _structure(self, lines, language='en')`
- **method `HumanReviewTestBase._decide`** [L81-84]: `def _decide(self, review_unit, **overrides)`
- **class `ResolveAndRenderTests(HumanReviewTestBase)`** [L87-151]
- **test `ResolveAndRenderTests.test_resolve_binds_draft_and_renders_source_and_hebrew`** [L88-101]: `def test_resolve_binds_draft_and_renders_source_and_hebrew(self)`
- **test `ResolveAndRenderTests.test_draft_and_review_of_configured_models_are_accepted`** [L103-122]: `def test_draft_and_review_of_configured_models_are_accepted(self)`
- **test `ResolveAndRenderTests.test_resolve_rejects_tampered_draft`** [L124-130]: `def test_resolve_rejects_tampered_draft(self)`
- **test `ResolveAndRenderTests.test_html_injection_in_source_and_candidate_is_escaped`** [L132-151]: `def test_html_injection_in_source_and_candidate_is_escaped(self)`
- **class `DecisionValidationTests(HumanReviewTestBase)`** [L154-305]
- **test `DecisionValidationTests.test_approve_no_risk_unit_without_review`** [L155-168]: `def test_approve_no_risk_unit_without_review(self)`
- **test `DecisionValidationTests.test_defer_never_approves`** [L170-181]: `def test_defer_never_approves(self)`
- **test `DecisionValidationTests.test_missing_review_blocks_approval_for_flagged_risk`** [L183-194]: `def test_missing_review_blocks_approval_for_flagged_risk(self)`
- **test `DecisionValidationTests.test_approve_with_review_and_correction_candidate`** [L196-216]: `def test_approve_with_review_and_correction_candidate(self)`
- **test `DecisionValidationTests.test_tampered_review_risk_flags_are_refused`** [L218-225]: `def test_tampered_review_risk_flags_are_refused(self)`
- **test `DecisionValidationTests.test_candidate_must_match_declared_origin`** [L227-237]: `def test_candidate_must_match_declared_origin(self)`
- **test `DecisionValidationTests.test_correction_origin_requires_an_actual_correction_on_record`** [L239-255]: `def test_correction_origin_requires_an_actual_correction_on_record(self)`
- **test `DecisionValidationTests.test_unexpected_field_including_actor_kind_is_refused`** [L257-268]: `def test_unexpected_field_including_actor_kind_is_refused(self)`
- **test `DecisionValidationTests.test_formal_failure_blocks_approval_without_documented_override`** [L270-292]: `def test_formal_failure_blocks_approval_without_documented_override(self)`
- **test `DecisionValidationTests.test_stale_pdf_hash_is_refused`** [L294-305]: `def test_stale_pdf_hash_is_refused(self)`
- **class `HistoryAndExportTests(HumanReviewTestBase)`** [L308-412]
- **test `HistoryAndExportTests.test_prior_decision_chain_and_latest_decision`** [L309-330]: `def test_prior_decision_chain_and_latest_decision(self)`
- **test `HistoryAndExportTests.test_prior_decision_hash_must_match_supplied_previous`** [L332-356]: `def test_prior_decision_hash_must_match_supplied_previous(self)`
- **test `HistoryAndExportTests.test_export_requires_currently_valid_approved_record`** [L358-382]: `def test_export_requires_currently_valid_approved_record(self)`
- **test `HistoryAndExportTests.test_export_rejects_record_stale_against_a_changed_draft`** [L384-398]: `def test_export_rejects_record_stale_against_a_changed_draft(self)`
- **test `HistoryAndExportTests.test_export_rejects_tampered_record_content`** [L400-412]: `def test_export_rejects_tampered_record_content(self)`
- **class `CliOutputOverwriteTests(HumanReviewTestBase)`** [L415-493]
- **test `CliOutputOverwriteTests.test_cli_render_decide_export_round_trip_and_refuses_overwrite`** [L416-493]: `def test_cli_render_decide_export_round_trip_and_refuses_overwrite(self)`

