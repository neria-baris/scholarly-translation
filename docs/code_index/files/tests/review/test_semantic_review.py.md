# `tests/review/test_semantic_review.py`

- Source: [tests/review/test_semantic_review.py](../../../../../tests/review/test_semantic_review.py)
- Kind: python
- Lines: 431

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import cmd_semantic_review` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 11, via unique basename)
- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.adapter import OpenAIConfigurationError, OpenAITextGenerationAdapter, PRICING_VERSION, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 14, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 20, via unique basename)
- `from scholarly_translation.core.records import Document, Page` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 21, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 22, via unique basename)
- `from scholarly_translation.review.semantic_review import SemanticReviewRequestError, build_semantic_review_request, detect_risk_triggers, run_semantic_review` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 23, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 29, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudget, build_translation_request` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 30, via unique basename)
- `from scholarly_translation.review.semantic_review import FakeSemanticCorrector` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 182, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 8, 9)

### Standard library

- `json` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 2)
- `types` (lines 6)
- `unittest` (lines 3, 4)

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

- **function `_human_decision`** [L33-37]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure_for_lines`** [L40-55]: `def _build_structure_for_lines(tmp_path, lines, language)`
- **function `_make_draft`** [L58-70]: `def _make_draft(structure, glossary, unit_id, draft_text, provider='mock', model='mock-translation-1')`
- **function `make_usage`** [L73-78]: `def make_usage(input_tokens=10, output_tokens=5)`
- **class `FakeResponses`** [L81-88]
- **method `FakeResponses.__init__`** [L82-83]: `def __init__(self, response=None, exc=None)`
- **method `FakeResponses.create`** [L85-88]: `def create(self, **kwargs)`
- **class `FakeClient`** [L91-93]
- **method `FakeClient.__init__`** [L92-93]: `def __init__(self, response=None, exc=None)`
- **class `SemanticReviewTestBase(unittest.TestCase)`** [L96-105]
- **method `SemanticReviewTestBase.setUp`** [L97-99]: `def setUp(self)`
- **method `SemanticReviewTestBase.tearDown`** [L101-102]: `def tearDown(self)`
- **method `SemanticReviewTestBase._structure`** [L104-105]: `def _structure(self, lines, language='en')`
- **class `RiskRoutingTests(SemanticReviewTestBase)`** [L108-141]
- **test `RiskRoutingTests.test_no_risk_is_not_triggered`** [L109-117]: `def test_no_risk_is_not_triggered(self)`
- **test `RiskRoutingTests.test_review_cache_tracks_policy_and_provider`** [L119-129]: `def test_review_cache_tracks_policy_and_provider(self)`
- **test `RiskRoutingTests.test_ocr_warning_bypasses_critic_to_human`** [L131-141]: `def test_ocr_warning_bypasses_critic_to_human(self)`
- **class `CorrectionWorkflowTests(SemanticReviewTestBase)`** [L144-230]
- **test `CorrectionWorkflowTests.test_negation_error_is_corrected_and_rechecked`** [L145-160]: `def test_negation_error_is_corrected_and_rechecked(self)`
- **test `CorrectionWorkflowTests.test_dismissed_false_positive`** [L162-171]: `def test_dismissed_false_positive(self)`
- **test `CorrectionWorkflowTests.test_no_second_correction_even_with_two_material_claims`** [L173-197]: `def test_no_second_correction_even_with_two_material_claims(self)`
- **test `CorrectionWorkflowTests.test_japanese_trigger_is_never_auto_corrected`** [L199-207]: `def test_japanese_trigger_is_never_auto_corrected(self)`
- **test `CorrectionWorkflowTests.test_formal_regression_after_correction_routes_to_human`** [L209-230]: `def test_formal_regression_after_correction_routes_to_human(self)`
- **class `TriggerTests(unittest.TestCase)`** [L233-245]
- **method `TriggerTests.tokens`** [L234-236]: `def tokens(self, text, language, kind, **kw)`
- **test `TriggerTests.test_contracted_and_other_negations`** [L238-242]: `def test_contracted_and_other_negations(self)`
- **test `TriggerTests.test_the_end_of_a_number_is_no_footnote_mark`** [L244-245]: `def test_the_end_of_a_number_is_no_footnote_mark(self)`
- **class `MalformedAndStaleInputTests(SemanticReviewTestBase)`** [L248-320]
- **test `MalformedAndStaleInputTests.test_stale_draft_is_refused_before_provider`** [L249-255]: `def test_stale_draft_is_refused_before_provider(self)`
- **test `MalformedAndStaleInputTests.test_missing_canonical_formal_finding_is_refused`** [L257-264]: `def test_missing_canonical_formal_finding_is_refused(self)`
- **test `MalformedAndStaleInputTests.test_claim_must_match_exact_risk_span`** [L266-287]: `def test_claim_must_match_exact_risk_span(self)`
- **test `MalformedAndStaleInputTests.test_failed_provider_draft_is_not_reviewable`** [L289-295]: `def test_failed_provider_draft_is_not_reviewable(self)`
- **test `MalformedAndStaleInputTests.test_non_hebrew_draft_is_not_reviewable`** [L297-302]: `def test_non_hebrew_draft_is_not_reviewable(self)`
- **test `MalformedAndStaleInputTests.test_malformed_critic_json_routes_to_human`** [L304-320]: `def test_malformed_critic_json_routes_to_human(self)`
- **class `OpenAIProviderTests(SemanticReviewTestBase)`** [L323-372]
- **method `OpenAIProviderTests.setUp`** [L324-332]: `def setUp(self)`
- **test `OpenAIProviderTests.test_missing_key_raises_before_network`** [L334-337]: `def test_missing_key_raises_before_network(self)`
- **test `OpenAIProviderTests.test_critic_transport_failure_is_explicit`** [L339-344]: `def test_critic_transport_failure_is_explicit(self)`
- **test `OpenAIProviderTests.test_budget_exhaustion_before_critic_call_is_explicit`** [L346-351]: `def test_budget_exhaustion_before_critic_call_is_explicit(self)`
- **test `OpenAIProviderTests.test_full_critic_and_correction_round_trip`** [L353-372]: `def test_full_critic_and_correction_round_trip(self)`
- **class `SemanticReviewCLITests(SemanticReviewTestBase)`** [L375-427]
- **test `SemanticReviewCLITests.test_mock_round_trip_writes_not_triggered_review`** [L376-396]: `def test_mock_round_trip_writes_not_triggered_review(self)`
- **test `SemanticReviewCLITests.test_refuses_to_overwrite_existing_review`** [L398-412]: `def test_refuses_to_overwrite_existing_review(self)`
- **test `SemanticReviewCLITests.test_unsafe_output_path_rejected`** [L414-427]: `def test_unsafe_output_path_rejected(self)`

