# `tests/models/test_chatgpt_plan.py`

- Source: [tests/models/test_chatgpt_plan.py](../../../../../tests/models/test_chatgpt_plan.py)
- Kind: python
- Lines: 450

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.account.openai_auth import OpenAISignedOut, OpenAISignInError` -> [scholarly_translation/account/openai_auth.py](../../scholarly_translation/account/openai_auth.py.md) (line 4, via unique basename)
- `from scholarly_translation.models.adapter import CacheablePrompt, ImagePrompt, OpenAIConfigurationError, RequestValidationError, TextGenerationAdapter, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 5, via unique basename)
- `from scholarly_translation.models.chatgpt_plan import ChatGPTPlanAdapter, PLAN_PROVIDER_ID, PLAN_RETRY_SECONDS, PlanFirstAdapter, PlanState, PlanUnavailableError` -> [scholarly_translation/models/chatgpt_plan.py](../../scholarly_translation/models/chatgpt_plan.py.md) (line 13, via unique basename)

### External (third-party)

- none

### Standard library

- `sys` (lines 266)
- `types` (lines 2)
- `unittest` (lines 1, 267)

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

- **function `usage`** [L23-27]: `def usage(i=10, o=5)`
- **function `completed_event`** [L30-34]: `def completed_event(text='שלום', status='completed', **extra)`
- **function `failed_event`** [L37-39]: `def failed_event(code)`
- **class `FakeStatusError(Exception)`** [L42-53]
- **method `FakeStatusError.__init__`** [L43-53]: `def __init__(self, status, code=None, via='body')`
- **class `FakeResponses`** [L56-66]
- **method `FakeResponses.__init__`** [L57-59]: `def __init__(self, script)`
- **method `FakeResponses.create`** [L61-66]: `def create(self, **kwargs)`
- **class `FakeClient`** [L69-71]
- **method `FakeClient.__init__`** [L70-71]: `def __init__(self, script)`
- **class `FakeAccount`** [L74-89]
- **method `FakeAccount.__init__`** [L75-79]: `def __init__(self, tokens=('tok-1', 'tok-2', 'tok-3'))`
- **method `FakeAccount.access_token`** [L81-86]: `def access_token(self)`
- **method `FakeAccount.invalidate_access_token`** [L88-89]: `def invalidate_access_token(self)`
- **function `make`** [L92-101]: `def make(script, account=None, **kw)`
- **class `PlanAdapterTests(unittest.TestCase)`** [L104-281]
- **test `PlanAdapterTests.test_success_sets_observed_provider_and_payload`** [L105-120]: `def test_success_sets_observed_provider_and_payload(self)`
- **test `PlanAdapterTests.test_cacheable_prompt_sent_as_plain_text`** [L122-127]: `def test_cacheable_prompt_sent_as_plain_text(self)`
- **test `PlanAdapterTests.test_image_prompt_sent_as_input_image`** [L129-135]: `def test_image_prompt_sent_as_input_image(self)`
- **test `PlanAdapterTests.test_reasoning_from_catalog_or_explicit`** [L137-146]: `def test_reasoning_from_catalog_or_explicit(self)`
- **test `PlanAdapterTests.test_streamed_deltas_used_when_output_text_missing`** [L148-153]: `def test_streamed_deltas_used_when_output_text_missing(self)`
- **test `PlanAdapterTests.test_truncated_and_empty_results`** [L155-165]: `def test_truncated_and_empty_results(self)`
- **test `PlanAdapterTests.test_http_error_codes_map_to_reasons`** [L167-187]: `def test_http_error_codes_map_to_reasons(self)`
- **test `PlanAdapterTests.test_failed_event_codes_map_to_reasons`** [L189-198]: `def test_failed_event_codes_map_to_reasons(self)`
- **test `PlanAdapterTests.test_mid_stream_failure_after_deltas`** [L200-206]: `def test_mid_stream_failure_after_deltas(self)`
- **test `PlanAdapterTests.test_unknown_failed_event_is_transport_failure`** [L208-212]: `def test_unknown_failed_event_is_transport_failure(self)`
- **test `PlanAdapterTests.test_ordinary_failures_are_failed_transport_without_message_leak`** [L214-223]: `def test_ordinary_failures_are_failed_transport_without_message_leak(self)`
- **test `PlanAdapterTests.test_401_invalidates_refreshes_and_retries_once`** [L225-231]: `def test_401_invalidates_refreshes_and_retries_once(self)`
- **test `PlanAdapterTests.test_second_401_is_temporary_unavailable`** [L233-238]: `def test_second_401_is_temporary_unavailable(self)`
- **test `PlanAdapterTests.test_invalid_user_code_triggers_refresh`** [L240-244]: `def test_invalid_user_code_triggers_refresh(self)`
- **test `PlanAdapterTests.test_signed_out_and_refresh_failure`** [L246-257]: `def test_signed_out_and_refresh_failure(self)`
- **test `PlanAdapterTests.test_error_messages_are_hebrew_and_token_free`** [L259-263]: `def test_error_messages_are_hebrew_and_token_free(self)`
- **test `PlanAdapterTests.test_default_client_built_lazily_with_sdk_settings`** [L265-281]: `def test_default_client_built_lazily_with_sdk_settings(self)`
- **class `FakeClock`** [L284-289]
- **method `FakeClock.__init__`** [L285-286]: `def __init__(self)`
- **method `FakeClock.__call__`** [L288-289]: `def __call__(self)`
- **class `StubAdapter(TextGenerationAdapter)`** [L292-304]
- **method `StubAdapter.__init__`** [L293-296]: `def __init__(self, outcomes, provider='openai')`
- **method `StubAdapter.generate`** [L298-304]: `def generate(self, prompt_text, model)`
- **class `PlanFirstTests(unittest.TestCase)`** [L307-446]
- **method `PlanFirstTests.setUp`** [L308-310]: `def setUp(self)`
- **method `PlanFirstTests.build`** [L312-315]: `def build(self, plan_outcomes, key_outcomes=(), fallback=True, auto=True)`
- **test `PlanFirstTests.test_ready_uses_plan`** [L317-323]: `def test_ready_uses_plan(self)`
- **test `PlanFirstTests.test_exhausted_falls_back_counts_pauses_and_retries`** [L325-346]: `def test_exhausted_falls_back_counts_pauses_and_retries(self)`
- **test `PlanFirstTests.test_retry_that_is_still_exhausted_pauses_again`** [L348-356]: `def test_retry_that_is_still_exhausted_pauses_again(self)`
- **test `PlanFirstTests.test_auto_fallback_off_raises`** [L358-370]: `def test_auto_fallback_off_raises(self)`
- **test `PlanFirstTests.test_no_fallback_adapter_raises`** [L372-375]: `def test_no_fallback_adapter_raises(self)`
- **test `PlanFirstTests.test_callable_auto_fallback_setting_is_read_each_call`** [L377-386]: `def test_callable_auto_fallback_setting_is_read_each_call(self)`
- **test `PlanFirstTests.test_unsupported_falls_back_for_that_call_only`** [L388-393]: `def test_unsupported_falls_back_for_that_call_only(self)`
- **test `PlanFirstTests.test_unavailable_and_signed_out_fall_back_without_pausing`** [L395-401]: `def test_unavailable_and_signed_out_fall_back_without_pausing(self)`
- **test `PlanFirstTests.test_not_eligible_pauses_until_reset`** [L403-413]: `def test_not_eligible_pauses_until_reset(self)`
- **test `PlanFirstTests.test_not_eligible_without_fallback_raises_not_eligible`** [L415-421]: `def test_not_eligible_without_fallback_raises_not_eligible(self)`
- **test `PlanFirstTests.test_failed_plan_result_is_returned_unchanged_and_state_kept`** [L423-432]: `def test_failed_plan_result_is_returned_unchanged_and_state_kept(self)`
- **test `PlanFirstTests.test_fallback_result_returned_unchanged`** [L434-438]: `def test_fallback_result_returned_unchanged(self)`
- **test `PlanFirstTests.test_plan_state_reset_clears_pause_but_not_counter`** [L440-446]: `def test_plan_state_reset_clears_pause_but_not_counter(self)`

