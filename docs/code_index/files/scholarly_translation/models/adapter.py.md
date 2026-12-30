# `scholarly_translation/models/adapter.py`

- Source: [scholarly_translation/models/adapter.py](../../../../../scholarly_translation/models/adapter.py)
- Kind: python
- Lines: 990

## Module docstring

> Gate 6: bounded provider-independent diagnostic request/result boundary.

## Imports

### Internal (repo files)

- `from . import catalog` -> [scholarly_translation/models/catalog.py](catalog.py.md) (line 18, via relative)
- `from .config import ModelConfigError, ProviderDefinition` -> [scholarly_translation/models/config.py](config.py.md) (line 19, via relative)

### External (third-party)

- `anthropic` (lines 786)
- `openai` (lines 310, 600, 905)

### Standard library

- `__future__` (lines 10)
- `base64` (lines 541, 545)
- `dataclasses` (lines 14)
- `datetime` (lines 15)
- `hashlib` (lines 12, 531)
- `os` (lines 302, 591, 778, 897)
- `time` (lines 13)
- `typing` (lines 16)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 509, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 594, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 622, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 754, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 101, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 510, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 569, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 596, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 645, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 659, import)
- [scholarly_translation/comics/edit.py](../comics/edit.py.md) (line 425, import)
- [scholarly_translation/comics/model.py](../comics/model.py.md) (line 19, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 40, import)
- [scholarly_translation/comics/review.py](../comics/review.py.md) (line 25, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 631, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 706, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 795, import)
- [scholarly_translation/models/chatgpt_plan.py](chatgpt_plan.py.md) (line 17, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 31, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 16, import)
- [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 25, import)
- [scholarly_translation/sources/scanned_ocr.py](../sources/scanned_ocr.py.md) (line 27, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 30, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 57, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 24, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 224, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 13, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 14, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 14, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 422, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 681, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 694, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 22, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 21, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 10, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 13, import)
- [tests/learning/test_learning_multilingual.py](../../tests/learning/test_learning_multilingual.py.md) (line 11, import)
- [tests/learning/test_learning_parallel.py](../../tests/learning/test_learning_parallel.py.md) (line 14, import)
- [tests/models/test_chatgpt_plan.py](../../tests/models/test_chatgpt_plan.py.md) (line 5, import)
- [tests/models/test_model_adapter.py](../../tests/models/test_model_adapter.py.md) (line 10, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 8, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 11, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 21, import)
- [tests/review/test_review_qa.py](../../tests/review/test_review_qa.py.md) (line 3, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 15, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 13, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 14, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 23, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 23, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 16, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 12, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 12, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 22, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 15, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 16, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 14, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 13, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 15, import)
- [tests/translate/test_rejection_retry.py](../../tests/translate/test_rejection_retry.py.md) (line 7, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 19, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 513, import)
- [tests/ui/test_automation_1.py](../../tests/ui/test_automation_1.py.md) (line 16, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 8, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 11, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 21, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 11, import)
- [tests/ui/test_ui_automation_contract.py](../../tests/ui/test_ui_automation_contract.py.md) (line 18, import)

## Top-level constants

- `IMAGE_TOKEN_ALLOWANCE`
- `MAX_RETRY_AFTER_SECONDS`
- `MAX_SOURCE_TEXT_CHARS`
- `MOCK_PLACEHOLDER_PREFIX`
- `MOCK_TRANSLATION_PLACEHOLDER_PREFIX`
- `OPENAI_MAX_OUTPUT_TOKENS`
- `OPENAI_MAX_RETRIES`
- `OPENAI_TIMEOUT_SECONDS`
- `PRICING_VERSION`
- `PROFILE_ID`
- `RATES_PER_MILLION`
- `REJECTION_RETRY_DELAYS`
- `RETRYABLE_REJECTION_STATUS`
- `SUPPORTED_MODELS`
- `SUPPORTED_PROVIDERS`
- `SYNTHETIC_MARKER`
- `TARGET_LANGUAGE`
- `TEXT_GENERATION_TIMEOUT_SECONDS`
- `_NOT_CONNECTED`

## Classes and functions

- **function `estimate_model_cost`** [L54-63]: `def estimate_model_cost(provider, model, token_usage, custom_rates=None)` - Model-aware list-price estimate, or "not_metered" if usage is missing/invalid.
- **class `RequestValidationError(ValueError)`** [L66-70] - Raised for a malformed or unsupported diagnostic request.
- **class `OpenAIConfigurationError(RuntimeError)`** [L73-74] - Local setup problem (missing key or SDK) detected before any network call.
- **class `DiagnosticRequest`** [L78-142] decorators: @dataclass(frozen=True) - Schema-1 diagnostic request. Not a Gate-7 translation job.
- **method `DiagnosticRequest.__post_init__`** [L93-126]: `def __post_init__(self) -> None`
- **method `DiagnosticRequest.to_dict`** [L128-142]: `def to_dict(self) -> dict`
- **class `DiagnosticResult`** [L146-186] decorators: @dataclass(frozen=True) - Schema-1 diagnostic result. Never translation memory or a final translation.
- **method `DiagnosticResult.to_dict`** [L166-186]: `def to_dict(self) -> dict`
- **function `compute_estimate`** [L189-215]: `def compute_estimate(token_usage: object, pricing_version: str = PRICING_VERSION) -> object` - List-price estimate from observed usage, or "not_metered" if usage is missing/invalid.
- **class `DiagnosticAdapter`** [L218-222] - Shared adapter contract: mock and OpenAI return the same result shape.
- **method `DiagnosticAdapter.run`** [L221-222]: `def run(self, request: DiagnosticRequest) -> DiagnosticResult`
- **class `MockDiagnosticAdapter(DiagnosticAdapter)`** [L225-248] - No network, no secret needed. Deterministic, conspicuous, non-billed.
- **method `MockDiagnosticAdapter.run`** [L228-248]: `def run(self, request: DiagnosticRequest) -> DiagnosticResult`
- **function `_extract_output_text`** [L251-255]: `def _extract_output_text(response) -> Optional[str]`
- **function `_extract_usage`** [L258-286]: `def _extract_usage(response) -> object`
- **class `OpenAIDiagnosticAdapter(DiagnosticAdapter)`** [L289-393] - Real calls only via the official OpenAI Python SDK, imported lazily.
- **method `OpenAIDiagnosticAdapter.__init__`** [L298-299]: `def __init__(self, client=None) -> None`
- **method `OpenAIDiagnosticAdapter._build_client`** [L301-319]: `def _build_client(self)`
- **method `OpenAIDiagnosticAdapter.run`** [L321-393]: `def run(self, request: DiagnosticRequest) -> DiagnosticResult`
- **function `build_adapter`** [L396-407]: `def build_adapter(provider: str, model: str, client=None) -> DiagnosticAdapter` - Build the adapter for a supported provider/model; never silently substitutes providers.
- **class `TextGenerationResult`** [L421-430] decorators: @dataclass(frozen=True) - Provider-independent result of a single text-generation call.
- **class `TextGenerationAdapter`** [L433-439] - Shared adapter contract: mock and OpenAI return the same result shape.
- **method `TextGenerationAdapter.generate`** [L438-439]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **function `_never_connected`** [L456-464]: `def _never_connected(exc)`
- **function `_rejected_unprocessed`** [L467-469]: `def _rejected_unprocessed(exc)`
- **function `_failure_kind`** [L472-476]: `def _failure_kind(exc)` - The exception class (and its cause's) for the error text, e.g.
- **function `_retry_delay`** [L479-485]: `def _retry_delay(exc, default)`
- **function `_with_rejection_retry`** [L488-501]: `def _with_rejection_retry(call, start, wall_seconds, sleep)` - Run ``call(progress)``; repeat it only after an explicit unprocessed rejection
- **class `CacheablePrompt(str)`** [L504-519] - A plain `str` (same text, same hashing/equality/identity everywhere)
- **method `CacheablePrompt.__new__`** [L515-519]: `def __new__(cls, stable_prefix: str, suffix: str)`
- **class `ImagePrompt(str)`** [L525-546] - A text prompt plus one image (PNG/JPEG bytes). The string value is the
- **method `ImagePrompt.__new__`** [L530-538]: `def __new__(cls, text: str, image_bytes: bytes, media_type: str = 'image/png')`
- **method `ImagePrompt.data_url`** [L540-542]: `def data_url(self)`
- **method `ImagePrompt.base64_data`** [L544-546]: `def base64_data(self)`
- **class `MockTextGenerationAdapter(TextGenerationAdapter)`** [L549-561] - No network, no secret needed. Conspicuous non-Hebrew placeholder, never a real translation.
- **method `MockTextGenerationAdapter.generate`** [L552-561]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **class `OpenAITextGenerationAdapter(TextGenerationAdapter)`** [L564-709] - Real calls only via the official OpenAI Python SDK, imported lazily.
- **method `OpenAITextGenerationAdapter.__init__`** [L573-588]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, reasoning=None, timeout=None, api_key=None, max_wall_seconds=3600) -> None`
- **method `OpenAITextGenerationAdapter._build_client`** [L590-608]: `def _build_client(self)`
- **method `OpenAITextGenerationAdapter._reasoning_effort`** [L610-617]: `def _reasoning_effort(self, model)`
- **method `OpenAITextGenerationAdapter.generate`** [L619-709]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **function `_anthropic_text`** [L712-718]: `def _anthropic_text(response)`
- **function `_anthropic_usage`** [L721-760]: `def _anthropic_usage(response)` - Normalize Anthropic usage: `input` is the uncached-plus-cache total
- **class `AnthropicTextGenerationAdapter(TextGenerationAdapter)`** [L763-858] - Anthropic Messages adapter behind the shared result boundary.
- **method `AnthropicTextGenerationAdapter.__init__`** [L766-775]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, timeout=None, api_key=None, max_wall_seconds=3600)`
- **method `AnthropicTextGenerationAdapter._build_client`** [L777-794]: `def _build_client(self)`
- **method `AnthropicTextGenerationAdapter.generate`** [L796-858]: `def generate(self, prompt_text, model)`
- **function `_chat_text`** [L861-866]: `def _chat_text(response)`
- **function `_chat_finish_reason`** [L869-873]: `def _chat_finish_reason(response)`
- **function `_chat_usage`** [L876-882]: `def _chat_usage(response)`
- **class `OpenAICompatibleTextGenerationAdapter(TextGenerationAdapter)`** [L885-947] - DeepSeek and explicitly configured OpenAI-compatible chat endpoints.
- **method `OpenAICompatibleTextGenerationAdapter.__init__`** [L888-894]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, timeout=None, api_key=None)`
- **method `OpenAICompatibleTextGenerationAdapter._build_client`** [L896-911]: `def _build_client(self)`
- **method `OpenAICompatibleTextGenerationAdapter.generate`** [L913-947]: `def generate(self, prompt_text, model)`
- **function `_default_provider`** [L950-956]: `def _default_provider(provider)`
- **function `build_translation_adapter`** [L959-990]: `def build_translation_adapter(provider: str, model: str, client=None, provider_definition=None, max_output_tokens=None, reasoning=None, timeout=None, api_key=None) -> TextGenerationAdapter` - Build exactly the configured adapter; never substitutes a fallback.

