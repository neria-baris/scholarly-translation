# `tests/ui/test_automation_1.py`

- Source: [tests/ui/test_automation_1.py](../../../../../tests/ui/test_automation_1.py)
- Kind: python
- Lines: 269

## Module docstring

> Focused tests for the AUTOMATION-1 model-catalogue/token-counting slice.

## Imports

### Internal (repo files)

- `from scholarly_translation.models import catalog` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 14, via unique basename)
- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 15, via unique basename)
- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter, OpenAICompatibleTextGenerationAdapter, OpenAITextGenerationAdapter, RequestValidationError, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities, ModelConfigError` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 23, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, PersistentBudget, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 24, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 11)
- `tempfile` (lines 9)
- `types` (lines 12)
- `unittest` (lines 10)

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

- **class `TokenCountingTests(unittest.TestCase)`** [L27-53]
- **test `TokenCountingTests.test_mixed_hebrew_japanese_latin_is_deterministic_and_bounded`** [L28-35]: `def test_mixed_hebrew_japanese_latin_is_deterministic_and_bounded(self)`
- **test `TokenCountingTests.test_byte_upper_bound_never_claims_word_count_guarantee`** [L37-43]: `def test_byte_upper_bound_never_claims_word_count_guarantee(self)`
- **test `TokenCountingTests.test_fits_within_uses_upper_bound_not_optimistic_count`** [L45-49]: `def test_fits_within_uses_upper_bound_not_optimistic_count(self)`
- **test `TokenCountingTests.test_rejects_non_string`** [L51-53]: `def test_rejects_non_string(self)`
- **class `ModelCatalogTests(unittest.TestCase)`** [L56-105]
- **test `ModelCatalogTests.test_known_model_cost_is_not_luna_rate`** [L57-63]: `def test_known_model_cost_is_not_luna_rate(self)`
- **test `ModelCatalogTests.test_long_context_multiplier_applies_to_entire_request`** [L65-78]: `def test_long_context_multiplier_applies_to_entire_request(self)`
- **test `ModelCatalogTests.test_unknown_model_is_labelled_conservative_not_luna`** [L80-85]: `def test_unknown_model_is_labelled_conservative_not_luna(self)`
- **test `ModelCatalogTests.test_custom_pricing_overrides_catalog`** [L87-93]: `def test_custom_pricing_overrides_catalog(self)`
- **test `ModelCatalogTests.test_malformed_usage_returns_none_not_a_guess`** [L95-97]: `def test_malformed_usage_returns_none_not_a_guess(self)`
- **test `ModelCatalogTests.test_validate_custom_pricing_rejects_non_finite_or_negative`** [L99-105]: `def test_validate_custom_pricing_rejects_non_finite_or_negative(self)`
- **class `ModelConfigCustomPricingTests(unittest.TestCase)`** [L108-126]
- **test `ModelConfigCustomPricingTests.test_capabilities_accept_valid_custom_pricing`** [L109-115]: `def test_capabilities_accept_valid_custom_pricing(self)`
- **test `ModelConfigCustomPricingTests.test_capabilities_reject_invalid_custom_pricing`** [L117-122]: `def test_capabilities_reject_invalid_custom_pricing(self)`
- **test `ModelConfigCustomPricingTests.test_capabilities_default_custom_pricing_is_none`** [L124-126]: `def test_capabilities_default_custom_pricing_is_none(self)`
- **class `EstimateModelCostTests(unittest.TestCase)`** [L129-138]
- **test `EstimateModelCostTests.test_estimate_model_cost_widens_beyond_openai`** [L130-135]: `def test_estimate_model_cost_widens_beyond_openai(self)`
- **test `EstimateModelCostTests.test_estimate_model_cost_not_metered_on_malformed_usage`** [L137-138]: `def test_estimate_model_cost_not_metered_on_malformed_usage(self)`
- **class `AnthropicUsageNormalizationTests(unittest.TestCase)`** [L141-184]
- **test `AnthropicUsageNormalizationTests.test_cache_read_and_creation_included_in_input_once`** [L142-161]: `def test_cache_read_and_creation_included_in_input_once(self)`
- **test `AnthropicUsageNormalizationTests.test_truncated_response_never_marked_completed`** [L163-174]: `def test_truncated_response_never_marked_completed(self)`
- **test `AnthropicUsageNormalizationTests.test_absent_stop_reason_is_legacy_compatible`** [L176-184]: `def test_absent_stop_reason_is_legacy_compatible(self)`
- **class `OpenAITruncationTests(unittest.TestCase)`** [L187-215]
- **test `OpenAITruncationTests.test_incomplete_max_output_tokens_never_completed`** [L188-198]: `def test_incomplete_max_output_tokens_never_completed(self)`
- **test `OpenAITruncationTests.test_reasoning_effort_rejected_when_unsupported`** [L200-203]: `def test_reasoning_effort_rejected_when_unsupported(self)`
- **test `OpenAITruncationTests.test_luna_documented_high_effort_can_be_requested`** [L205-215]: `def test_luna_documented_high_effort_can_be_requested(self)`
- **class `ChatTruncationTests(unittest.TestCase)`** [L218-229]
- **test `ChatTruncationTests.test_finish_reason_length_never_completed`** [L219-229]: `def test_finish_reason_length_never_completed(self)`
- **class `PersistentBudgetCallOutputCapTests(unittest.TestCase)`** [L232-265]
- **method `PersistentBudgetCallOutputCapTests.setUp`** [L233-236]: `def setUp(self)`
- **method `PersistentBudgetCallOutputCapTests.tearDown`** [L238-240]: `def tearDown(self)`
- **test `PersistentBudgetCallOutputCapTests.test_call_output_cap_defaults_to_task_cap`** [L242-247]: `def test_call_output_cap_defaults_to_task_cap(self)`
- **test `PersistentBudgetCallOutputCapTests.test_call_output_cap_cannot_exceed_task_ceiling`** [L249-254]: `def test_call_output_cap_cannot_exceed_task_ceiling(self)`
- **test `PersistentBudgetCallOutputCapTests.test_different_models_price_differently_under_one_task`** [L256-265]: `def test_different_models_price_differently_under_one_task(self)`

