# `scholarly_translation/models/chatgpt_plan.py`

- Source: [scholarly_translation/models/chatgpt_plan.py](../../../../../scholarly_translation/models/chatgpt_plan.py)
- Kind: python
- Lines: 350

## Module docstring

> Plan-first text generation through "Sign in with ChatGPT" plan usage.

## Imports

### Internal (repo files)

- `from . import catalog` -> [scholarly_translation/models/catalog.py](catalog.py.md) (line 16, via relative)
- `from .adapter import OpenAIConfigurationError, ImagePrompt, RequestValidationError, TEXT_GENERATION_TIMEOUT_SECONDS, TextGenerationAdapter, TextGenerationResult, _extract_output_text, _extract_usage, _failure_kind` -> [scholarly_translation/models/adapter.py](adapter.py.md) (line 17, via relative)
- `from ..account.openai_auth import OpenAISignedOut, OpenAISignInError` -> [scholarly_translation/account/openai_auth.py](../account/openai_auth.py.md) (line 186, via relative) (inside a function)

### External (third-party)

- `openai` (lines 172)

### Standard library

- `__future__` (lines 9)
- `datetime` (lines 13)
- `threading` (lines 11)
- `time` (lines 12)
- `typing` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 511, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 747, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 78, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 477, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 497, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 706, import)
- [tests/models/test_chatgpt_plan.py](../../tests/models/test_chatgpt_plan.py.md) (line 13, import)

## Top-level constants

- `PLAN_BASE_URL`
- `PLAN_PROVIDER_ID`
- `PLAN_RETRY_SECONDS`
- `_CODE_REASONS`
- `_INVALID_USER`
- `_MESSAGES`

## Classes and functions

- **class `PlanUnavailableError(OpenAIConfigurationError)`** [L53-60] - The ChatGPT plan cannot serve this call. ``reason`` is one of
- **method `PlanUnavailableError.__init__`** [L58-60]: `def __init__(self, reason: str, message: Optional[str] = None)`
- **function `_iso`** [L63-66]: `def _iso(timestamp: Optional[float]) -> Optional[str]`
- **class `PlanState`** [L69-124] - Thread-safe plan availability for one server process.
- **method `PlanState.__init__`** [L72-80]: `def __init__(self, clock=time.time, retry_seconds: float = PLAN_RETRY_SECONDS)`
- **method `PlanState.snapshot`** [L82-87]: `def snapshot(self) -> dict`
- **method `PlanState.reset`** [L89-92]: `def reset(self) -> None` - On sign-in / sign-out: the plan is presumed ready again.
- **method `PlanState.usable`** [L94-99]: `def usable(self) -> bool` - True when a plan call should be tried now (ready, or exhausted and the pause is over).
- **method `PlanState.blocking_reason`** [L101-103]: `def blocking_reason(self) -> str`
- **method `PlanState.mark_ready`** [L105-106]: `def mark_ready(self) -> None`
- **method `PlanState.mark_exhausted`** [L108-113]: `def mark_exhausted(self) -> None`
- **method `PlanState.mark_not_eligible`** [L115-119]: `def mark_not_eligible(self) -> None`
- **method `PlanState.note_fallback`** [L121-124]: `def note_fallback(self) -> None`
- **function `_body_code`** [L127-134]: `def _body_code(body) -> Optional[str]`
- **function `_error_code`** [L137-146]: `def _error_code(exc) -> Optional[str]` - The plan error code carried by an SDK status error (``body`` or response JSON).
- **function `_reason_for_code`** [L149-150]: `def _reason_for_code(code: Optional[str]) -> Optional[str]`
- **class `_Unauthorized(Exception)`** [L153-154]
- **class `ChatGPTPlanAdapter(TextGenerationAdapter)`** [L157-314] - Generation billed to the user's ChatGPT plan. ``client_factory(access_token)``
- **method `ChatGPTPlanAdapter.__init__`** [L161-166]: `def __init__(self, account, reasoning=None, timeout=None, client_factory=None, max_wall_seconds=3600)`
- **method `ChatGPTPlanAdapter._build_client`** [L168-175]: `def _build_client(self, access_token)`
- **method `ChatGPTPlanAdapter._reasoning_effort`** [L177-183]: `def _reasoning_effort(self, model)`
- **method `ChatGPTPlanAdapter._token`** [L185-192]: `def _token(self)`
- **method `ChatGPTPlanAdapter._payload`** [L194-205]: `def _payload(self, prompt_text, model, reasoning_effort)`
- **method `ChatGPTPlanAdapter._consume`** [L207-242]: `def _consume(self, client, payload, start)` - Stream until the response ends; returns (response, streamed_text).
- **method `ChatGPTPlanAdapter._classify`** [L245-257]: `def _classify(exc)` decorators: @staticmethod - A plan-specific failure as a PlanUnavailableError or _Unauthorized, else None.
- **method `ChatGPTPlanAdapter.generate`** [L259-314]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **class `PlanFirstAdapter(TextGenerationAdapter)`** [L317-350] - Plan first; the API-key adapter only by the user's explicit auto-fallback choice.
- **method `PlanFirstAdapter.__init__`** [L320-324]: `def __init__(self, plan_adapter, plan_state, fallback_adapter=None, auto_fallback=True)`
- **method `PlanFirstAdapter._may_fall_back`** [L326-328]: `def _may_fall_back(self) -> bool`
- **method `PlanFirstAdapter._continue_with_key`** [L330-334]: `def _continue_with_key(self, error, prompt_text, model)`
- **method `PlanFirstAdapter.generate`** [L336-350]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`

