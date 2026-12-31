# `tests/translate/test_rejection_retry.py`

- Source: [tests/translate/test_rejection_retry.py](../../../../../tests/translate/test_rejection_retry.py)
- Kind: python
- Lines: 159

## Module docstring

> Automatic resend only after an explicit unprocessed provider rejection (HTTP 429/5xx
> before any output) or a connection that never opened. Ambiguous failures (dropped
> connection, read timeout, mid-stream) are never resent.

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter, OpenAITextGenerationAdapter, ProviderRefusedError, REJECTION_RETRY_DELAYS` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 7, via unique basename)

### External (third-party)

- none

### Standard library

- `types` (lines 5)
- `unittest` (lines 4)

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

- **function `not_connected`** [L12-17]: `def not_connected(name='ConnectError')` - An SDK connection error caused by an httpx error that never opened a connection.
- **class `StatusError(Exception)`** [L20-24]
- **method `StatusError.__init__`** [L21-24]: `def __init__(self, status_code, retry_after=None)`
- **function `openai_response`** [L27-30]: `def openai_response()`
- **class `Scripted`** [L33-43] - Raises/returns the scripted outcomes in order and counts sends.
- **method `Scripted.__init__`** [L35-36]: `def __init__(self, *outcomes)`
- **method `Scripted.__call__`** [L38-43]: `def __call__(self, **payload)`
- **class `RejectionRetryTests(unittest.TestCase)`** [L46-155]
- **method `RejectionRetryTests.adapter`** [L47-53]: `def adapter(self, *outcomes, max_output_tokens=1000)`
- **test `RejectionRetryTests.test_rate_limit_and_overload_are_resent_with_backoff`** [L55-59]: `def test_rate_limit_and_overload_are_resent_with_backoff(self)`
- **test `RejectionRetryTests.test_retry_after_header_is_honoured_within_bound`** [L61-65]: `def test_retry_after_header_is_honoured_within_bound(self)`
- **test `RejectionRetryTests.test_gives_up_after_bounded_attempts`** [L67-71]: `def test_gives_up_after_bounded_attempts(self)`
- **test `RejectionRetryTests.test_ambiguous_and_client_errors_are_never_resent`** [L73-81]: `def test_ambiguous_and_client_errors_are_never_resent(self)`
- **test `RejectionRetryTests.test_a_refused_key_or_an_empty_account_stops_at_once`** [L83-90]: `def test_a_refused_key_or_an_empty_account_stops_at_once(self)`
- **test `RejectionRetryTests.test_an_empty_account_reported_inside_the_stream_stops_at_once`** [L92-112]: `def test_an_empty_account_reported_inside_the_stream_stops_at_once(self)`
- **test `RejectionRetryTests.test_connection_that_never_opened_is_resent`** [L114-118]: `def test_connection_that_never_opened_is_resent(self)`
- **test `RejectionRetryTests.test_dropped_connection_is_not_resent_and_names_the_error`** [L120-123]: `def test_dropped_connection_is_not_resent_and_names_the_error(self)`
- **test `RejectionRetryTests.test_stream_failure_after_output_started_is_not_resent`** [L125-144]: `def test_stream_failure_after_output_started_is_not_resent(self)`
- **test `RejectionRetryTests.test_anthropic_overloaded_is_resent`** [L146-155]: `def test_anthropic_overloaded_is_resent(self)`

