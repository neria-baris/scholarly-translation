# `tests/models/test_model_adapter.py`

- Source: [tests/models/test_model_adapter.py](../../../../../tests/models/test_model_adapter.py)
- Kind: python
- Lines: 274

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import cmd_probe_provider` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 9, via unique basename)
- `from scholarly_translation.models.adapter import DiagnosticRequest, OpenAIConfigurationError, OpenAIDiagnosticAdapter, MockDiagnosticAdapter, RequestValidationError, SYNTHETIC_MARKER, build_adapter, compute_estimate` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 10, via unique basename)

### External (third-party)

- none

### Standard library

- `hashlib` (lines 1)
- `json` (lines 2)
- `pathlib` (lines 6)
- `tempfile` (lines 3)
- `types` (lines 7)
- `unittest` (lines 4, 5)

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

- `SOURCE_HASH`
- `SOURCE_TEXT`

## Classes and functions

- **function `make_request`** [L25-40]: `def make_request(**overrides)`
- **class `DiagnosticRequestTests(unittest.TestCase)`** [L43-85]
- **test `DiagnosticRequestTests.test_valid_request_constructs`** [L44-46]: `def test_valid_request_constructs(self)`
- **test `DiagnosticRequestTests.test_wrong_profile_rejected`** [L48-50]: `def test_wrong_profile_rejected(self)`
- **test `DiagnosticRequestTests.test_wrong_marker_rejected`** [L52-54]: `def test_wrong_marker_rejected(self)`
- **test `DiagnosticRequestTests.test_wrong_target_language_rejected`** [L56-58]: `def test_wrong_target_language_rejected(self)`
- **test `DiagnosticRequestTests.test_mismatched_hash_rejected`** [L60-62]: `def test_mismatched_hash_rejected(self)`
- **test `DiagnosticRequestTests.test_oversized_text_rejected`** [L64-67]: `def test_oversized_text_rejected(self)`
- **test `DiagnosticRequestTests.test_unsupported_provider_rejected`** [L69-71]: `def test_unsupported_provider_rejected(self)`
- **test `DiagnosticRequestTests.test_unsupported_model_rejected`** [L73-75]: `def test_unsupported_model_rejected(self)`
- **test `DiagnosticRequestTests.test_empty_request_id_rejected`** [L77-79]: `def test_empty_request_id_rejected(self)`
- **test `DiagnosticRequestTests.test_error_message_excludes_source_text`** [L81-85]: `def test_error_message_excludes_source_text(self)`
- **class `MockAdapterTests(unittest.TestCase)`** [L88-105]
- **test `MockAdapterTests.test_mock_is_deterministic_placeholder_and_unbilled`** [L89-97]: `def test_mock_is_deterministic_placeholder_and_unbilled(self)`
- **test `MockAdapterTests.test_build_adapter_mock`** [L99-101]: `def test_build_adapter_mock(self)`
- **test `MockAdapterTests.test_build_adapter_rejects_unsupported`** [L103-105]: `def test_build_adapter_rejects_unsupported(self)`
- **class `PricingEstimateTests(unittest.TestCase)`** [L108-139]
- **test `PricingEstimateTests.test_missing_usage_not_metered`** [L109-110]: `def test_missing_usage_not_metered(self)`
- **test `PricingEstimateTests.test_empty_dict_not_metered`** [L112-113]: `def test_empty_dict_not_metered(self)`
- **test `PricingEstimateTests.test_negative_field_not_metered`** [L115-116]: `def test_negative_field_not_metered(self)`
- **test `PricingEstimateTests.test_non_numeric_field_not_metered`** [L118-119]: `def test_non_numeric_field_not_metered(self)`
- **test `PricingEstimateTests.test_bool_field_not_metered`** [L121-122]: `def test_bool_field_not_metered(self)`
- **test `PricingEstimateTests.test_valid_usage_computes_expected_cost`** [L124-127]: `def test_valid_usage_computes_expected_cost(self)`
- **test `PricingEstimateTests.test_cached_tokens_are_not_charged_twice`** [L129-130]: `def test_cached_tokens_are_not_charged_twice(self)`
- **test `PricingEstimateTests.test_missing_required_usage_is_not_metered`** [L132-133]: `def test_missing_required_usage_is_not_metered(self)`
- **test `PricingEstimateTests.test_subtoken_count_exceeding_input_is_not_metered`** [L135-136]: `def test_subtoken_count_exceeding_input_is_not_metered(self)`
- **test `PricingEstimateTests.test_wrong_pricing_version_not_metered`** [L138-139]: `def test_wrong_pricing_version_not_metered(self)`
- **class `FakeResponses`** [L142-153]
- **method `FakeResponses.__init__`** [L143-146]: `def __init__(self, response=None, exc=None, captured=None)`
- **method `FakeResponses.create`** [L148-153]: `def create(self, **kwargs)`
- **class `FakeClient`** [L156-158]
- **method `FakeClient.__init__`** [L157-158]: `def __init__(self, response=None, exc=None, captured=None)`
- **function `make_usage`** [L161-167]: `def make_usage(input_tokens=10, output_tokens=5, cached=0, reasoning=0, cache_write=0)`
- **class `OpenAIAdapterFakeClientTests(unittest.TestCase)`** [L170-229]
- **test `OpenAIAdapterFakeClientTests.test_successful_call_shape_and_exact_request_params`** [L171-190]: `def test_successful_call_shape_and_exact_request_params(self)`
- **test `OpenAIAdapterFakeClientTests.test_empty_response_text_is_explicit_failure`** [L192-199]: `def test_empty_response_text_is_explicit_failure(self)`
- **test `OpenAIAdapterFakeClientTests.test_incomplete_response_with_text_is_failure`** [L201-206]: `def test_incomplete_response_with_text_is_failure(self)`
- **test `OpenAIAdapterFakeClientTests.test_transport_exception_is_sanitized_failure`** [L208-214]: `def test_transport_exception_is_sanitized_failure(self)`
- **test `OpenAIAdapterFakeClientTests.test_missing_usage_is_not_metered`** [L216-222]: `def test_missing_usage_is_not_metered(self)`
- **test `OpenAIAdapterFakeClientTests.test_no_key_no_sdk_no_network_attempt`** [L224-229]: `def test_no_key_no_sdk_no_network_attempt(self)`
- **class `ProbeProviderCLITests(unittest.TestCase)`** [L232-270]
- **test `ProbeProviderCLITests.test_mock_round_trip_writes_result`** [L233-243]: `def test_mock_round_trip_writes_result(self)`
- **test `ProbeProviderCLITests.test_refuses_to_overwrite_existing_result`** [L245-250]: `def test_refuses_to_overwrite_existing_result(self)`
- **test `ProbeProviderCLITests.test_unwritable_output_shape_returns_error`** [L252-257]: `def test_unwritable_output_shape_returns_error(self)`
- **test `ProbeProviderCLITests.test_openai_refuses_without_configuration`** [L259-265]: `def test_openai_refuses_without_configuration(self)`
- **test `ProbeProviderCLITests.test_unsafe_output_path_rejected`** [L267-270]: `def test_unsafe_output_path_rejected(self)`

