# `tests/models/test_model_adapter.py`

- Source: [tests/models/test_model_adapter.py](../../../../../tests/models/test_model_adapter.py)
- Kind: python
- Lines: 85

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import CacheablePrompt, OpenAITextGenerationAdapter, compute_estimate` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 4, via unique basename)

### External (third-party)

- none

### Standard library

- `types` (lines 2)
- `unittest` (lines 1)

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

- **class `PricingEstimateTests(unittest.TestCase)`** [L7-38]
- **test `PricingEstimateTests.test_missing_usage_not_metered`** [L8-9]: `def test_missing_usage_not_metered(self)`
- **test `PricingEstimateTests.test_empty_dict_not_metered`** [L11-12]: `def test_empty_dict_not_metered(self)`
- **test `PricingEstimateTests.test_negative_field_not_metered`** [L14-15]: `def test_negative_field_not_metered(self)`
- **test `PricingEstimateTests.test_non_numeric_field_not_metered`** [L17-18]: `def test_non_numeric_field_not_metered(self)`
- **test `PricingEstimateTests.test_bool_field_not_metered`** [L20-21]: `def test_bool_field_not_metered(self)`
- **test `PricingEstimateTests.test_valid_usage_computes_expected_cost`** [L23-26]: `def test_valid_usage_computes_expected_cost(self)`
- **test `PricingEstimateTests.test_cached_tokens_are_not_charged_twice`** [L28-29]: `def test_cached_tokens_are_not_charged_twice(self)`
- **test `PricingEstimateTests.test_missing_required_usage_is_not_metered`** [L31-32]: `def test_missing_required_usage_is_not_metered(self)`
- **test `PricingEstimateTests.test_subtoken_count_exceeding_input_is_not_metered`** [L34-35]: `def test_subtoken_count_exceeding_input_is_not_metered(self)`
- **test `PricingEstimateTests.test_wrong_pricing_version_not_metered`** [L37-38]: `def test_wrong_pricing_version_not_metered(self)`
- **function `make_usage`** [L41-47]: `def make_usage(input_tokens=10, output_tokens=5, cached=0, reasoning=0, cache_write=0)`
- **class `OpenAIAdapterFakeClientTests(unittest.TestCase)`** [L50-81]
- **method `OpenAIAdapterFakeClientTests.generate`** [L51-53]: `def generate(self, **response)`
- **test `OpenAIAdapterFakeClientTests.test_the_keys_of_an_answer_are_required_by_a_strict_schema`** [L55-66]: `def test_the_keys_of_an_answer_are_required_by_a_strict_schema(self)`
- **test `OpenAIAdapterFakeClientTests.test_successful_call_reports_text_and_usage`** [L68-72]: `def test_successful_call_reports_text_and_usage(self)`
- **test `OpenAIAdapterFakeClientTests.test_incomplete_response_with_text_is_failure`** [L74-77]: `def test_incomplete_response_with_text_is_failure(self)`
- **test `OpenAIAdapterFakeClientTests.test_missing_usage_is_not_metered`** [L79-81]: `def test_missing_usage_is_not_metered(self)`

