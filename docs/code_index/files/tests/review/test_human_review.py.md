# `tests/review/test_human_review.py`

- Source: [tests/review/test_human_review.py](../../../../../tests/review/test_human_review.py)
- Kind: python
- Lines: 474

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 9, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 10, via unique basename)
- `from scholarly_translation.review.human_review import HumanReviewRequestError, decision_template, export_bilingual_html, latest_decision, render_review_page, resolve_review_unit, run_human_review` -> [scholarly_translation/review/human_review.py](../../scholarly_translation/review/human_review.py.md) (line 11, via unique basename)
- `from scholarly_translation.models.adapter import PRICING_VERSION` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 20, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 21, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 22, via unique basename)
- `from scholarly_translation.review.semantic_review import build_semantic_review_request, run_semantic_review` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 23, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings, fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 24, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudget, build_translation_request` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 25, via unique basename)
- `from scholarly_translation.__main__ import cmd_human_review_decide, cmd_human_review_export, cmd_human_review_render` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 396, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 6, 7)

### Standard library

- `json` (lines 394)
- `pathlib` (lines 3)
- `tempfile` (lines 1)
- `types` (lines 4)
- `unittest` (lines 2)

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

- **function `_human_decision`** [L28-32]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure_for_lines`** [L35-50]: `def _build_structure_for_lines(tmp_path, lines, language='en')`
- **function `_make_draft`** [L53-65]: `def _make_draft(structure, glossary, unit_id, draft_text, provider='mock', model='mock-translation-1')`
- **class `HumanReviewTestBase(unittest.TestCase)`** [L68-82]
- **method `HumanReviewTestBase.setUp`** [L69-71]: `def setUp(self)`
- **method `HumanReviewTestBase.tearDown`** [L73-74]: `def tearDown(self)`
- **method `HumanReviewTestBase._structure`** [L76-77]: `def _structure(self, lines, language='en')`
- **method `HumanReviewTestBase._decide`** [L79-82]: `def _decide(self, review_unit, **overrides)`
- **class `ResolveAndRenderTests(HumanReviewTestBase)`** [L85-128]
- **test `ResolveAndRenderTests.test_resolve_binds_draft_and_renders_source_and_hebrew`** [L86-99]: `def test_resolve_binds_draft_and_renders_source_and_hebrew(self)`
- **test `ResolveAndRenderTests.test_resolve_rejects_tampered_draft`** [L101-107]: `def test_resolve_rejects_tampered_draft(self)`
- **test `ResolveAndRenderTests.test_html_injection_in_source_and_candidate_is_escaped`** [L109-128]: `def test_html_injection_in_source_and_candidate_is_escaped(self)`
- **class `DecisionValidationTests(HumanReviewTestBase)`** [L131-282]
- **test `DecisionValidationTests.test_approve_no_risk_unit_without_review`** [L132-145]: `def test_approve_no_risk_unit_without_review(self)`
- **test `DecisionValidationTests.test_defer_never_approves`** [L147-158]: `def test_defer_never_approves(self)`
- **test `DecisionValidationTests.test_missing_review_blocks_approval_for_flagged_risk`** [L160-171]: `def test_missing_review_blocks_approval_for_flagged_risk(self)`
- **test `DecisionValidationTests.test_approve_with_review_and_correction_candidate`** [L173-193]: `def test_approve_with_review_and_correction_candidate(self)`
- **test `DecisionValidationTests.test_tampered_review_risk_flags_are_refused`** [L195-202]: `def test_tampered_review_risk_flags_are_refused(self)`
- **test `DecisionValidationTests.test_candidate_must_match_declared_origin`** [L204-214]: `def test_candidate_must_match_declared_origin(self)`
- **test `DecisionValidationTests.test_correction_origin_requires_an_actual_correction_on_record`** [L216-232]: `def test_correction_origin_requires_an_actual_correction_on_record(self)`
- **test `DecisionValidationTests.test_unexpected_field_including_actor_kind_is_refused`** [L234-245]: `def test_unexpected_field_including_actor_kind_is_refused(self)`
- **test `DecisionValidationTests.test_formal_failure_blocks_approval_without_documented_override`** [L247-269]: `def test_formal_failure_blocks_approval_without_documented_override(self)`
- **test `DecisionValidationTests.test_stale_pdf_hash_is_refused`** [L271-282]: `def test_stale_pdf_hash_is_refused(self)`
- **class `HistoryAndExportTests(HumanReviewTestBase)`** [L285-389]
- **test `HistoryAndExportTests.test_prior_decision_chain_and_latest_decision`** [L286-307]: `def test_prior_decision_chain_and_latest_decision(self)`
- **test `HistoryAndExportTests.test_prior_decision_hash_must_match_supplied_previous`** [L309-333]: `def test_prior_decision_hash_must_match_supplied_previous(self)`
- **test `HistoryAndExportTests.test_export_requires_currently_valid_approved_record`** [L335-359]: `def test_export_requires_currently_valid_approved_record(self)`
- **test `HistoryAndExportTests.test_export_rejects_record_stale_against_a_changed_draft`** [L361-375]: `def test_export_rejects_record_stale_against_a_changed_draft(self)`
- **test `HistoryAndExportTests.test_export_rejects_tampered_record_content`** [L377-389]: `def test_export_rejects_tampered_record_content(self)`
- **class `CliOutputOverwriteTests(HumanReviewTestBase)`** [L392-470]
- **test `CliOutputOverwriteTests.test_cli_render_decide_export_round_trip_and_refuses_overwrite`** [L393-470]: `def test_cli_render_decide_export_round_trip_and_refuses_overwrite(self)`

