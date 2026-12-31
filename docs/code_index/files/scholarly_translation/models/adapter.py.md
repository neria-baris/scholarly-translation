# `scholarly_translation/models/adapter.py`

- Source: [scholarly_translation/models/adapter.py](../../../../../scholarly_translation/models/adapter.py)
- Kind: python
- Lines: 749

## Module docstring

> Provider-independent text-generation adapters (provider plumbing only).

## Imports

### Internal (repo files)

- `from . import catalog` -> [scholarly_translation/models/catalog.py](catalog.py.md) (line 15, via relative)
- `from .config import ModelConfigError, ProviderDefinition` -> [scholarly_translation/models/config.py](config.py.md) (line 16, via relative)

### External (third-party)

- `anthropic` (lines 541)
- `openai` (lines 347, 662)

### Standard library

- `__future__` (lines 8)
- `base64` (lines 288, 292)
- `dataclasses` (lines 12)
- `hashlib` (lines 278)
- `os` (lines 338, 533, 654)
- `re` (lines 10)
- `time` (lines 11)
- `typing` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 100, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 511, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 570, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 597, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 646, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 660, import)
- [scholarly_translation/comics/edit.py](../comics/edit.py.md) (line 425, import)
- [scholarly_translation/comics/model.py](../comics/model.py.md) (line 19, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 43, import)
- [scholarly_translation/comics/review.py](../comics/review.py.md) (line 25, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 630, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 689, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 795, import)
- [scholarly_translation/models/chatgpt_plan.py](chatgpt_plan.py.md) (line 17, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 31, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 16, import)
- [scholarly_translation/sources/scanned_ocr.py](../sources/scanned_ocr.py.md) (line 27, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 30, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 58, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 24, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 228, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 13, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 14, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 12, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 414, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 624, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 637, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 14, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 22, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 21, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 10, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 13, import)
- [tests/learning/test_learning_multilingual.py](../../tests/learning/test_learning_multilingual.py.md) (line 11, import)
- [tests/learning/test_learning_parallel.py](../../tests/learning/test_learning_parallel.py.md) (line 14, import)
- [tests/models/test_chatgpt_plan.py](../../tests/models/test_chatgpt_plan.py.md) (line 5, import)
- [tests/models/test_model_adapter.py](../../tests/models/test_model_adapter.py.md) (line 4, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 8, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 11, import)
- [tests/review/test_review_qa.py](../../tests/review/test_review_qa.py.md) (line 3, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 15, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 13, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 23, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 23, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 17, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 12, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 12, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 22, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 16, import)
- [tests/translate/test_meaning_review.py](../../tests/translate/test_meaning_review.py.md) (line 9, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 16, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 15, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 13, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 15, import)
- [tests/translate/test_rejection_retry.py](../../tests/translate/test_rejection_retry.py.md) (line 7, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 17, import)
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
- `MOCK_TRANSLATION_PLACEHOLDER_PREFIX`
- `OPENAI_MAX_OUTPUT_TOKENS`
- `OPENAI_MAX_RETRIES`
- `PRICING_VERSION`
- `RATES_PER_MILLION`
- `REJECTION_RETRY_DELAYS`
- `RETRYABLE_REJECTION_STATUS`
- `TEXT_GENERATION_TIMEOUT_SECONDS`
- `_BEFORE_OUTPUT`
- `_NOT_CONNECTED`

## Classes and functions

- **function `estimate_model_cost`** [L33-42]: `def estimate_model_cost(provider, model, token_usage, custom_rates=None)` - Model-aware list-price estimate, or "not_metered" if usage is missing/invalid.
- **class `RequestValidationError(ValueError)`** [L45-49] - Raised for a malformed or unsupported request.
- **class `OpenAIConfigurationError(RuntimeError)`** [L52-53] - Local setup problem (missing key or SDK) detected before any network call.
- **class `ProviderRefusedError(OpenAIConfigurationError)`** [L56-68] - The provider refused the key, the permission or the empty account before doing any work:
- **method `ProviderRefusedError.__init__`** [L67-68]: `def __init__(self, reason)`
- **function `compute_estimate`** [L71-97]: `def compute_estimate(token_usage: object, pricing_version: str = PRICING_VERSION) -> object` - List-price estimate from observed usage, or "not_metered" if usage is missing/invalid.
- **function `_extract_output_text`** [L100-104]: `def _extract_output_text(response) -> Optional[str]`
- **function `_extract_usage`** [L107-135]: `def _extract_usage(response) -> object`
- **class `TextGenerationResult`** [L146-155] decorators: @dataclass(frozen=True) - Provider-independent result of a single text-generation call.
- **class `TextGenerationAdapter`** [L158-164] - Shared adapter contract: mock and OpenAI return the same result shape.
- **method `TextGenerationAdapter.generate`** [L163-164]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **function `_never_connected`** [L183-191]: `def _never_connected(exc)`
- **function `_rejected_unprocessed`** [L194-196]: `def _rejected_unprocessed(exc)`
- **function `_refused`** [L199-206]: `def _refused(exc)` - "credit", "key" or "permission" when the provider refused the account, the key or the use of the
- **function `_failure_kind`** [L209-215]: `def _failure_kind(exc)` - The exception class (and its cause's) for the error text, e.g.
- **function `_retry_delay`** [L218-224]: `def _retry_delay(exc, default)`
- **function `_with_rejection_retry`** [L227-243]: `def _with_rejection_retry(call, start, wall_seconds, sleep)` - Run ``call(progress)``; repeat it only after an explicit unprocessed rejection
- **class `CacheablePrompt(str)`** [L246-266] - A plain `str` (same text, same hashing/equality/identity everywhere)
- **method `CacheablePrompt.__new__`** [L261-266]: `def __new__(cls, stable_prefix: str, suffix: str, answer_keys=None)`
- **class `ImagePrompt(str)`** [L272-293] - A text prompt plus one image (PNG/JPEG bytes). The string value is the
- **method `ImagePrompt.__new__`** [L277-285]: `def __new__(cls, text: str, image_bytes: bytes, media_type: str = 'image/png')`
- **method `ImagePrompt.data_url`** [L287-289]: `def data_url(self)`
- **method `ImagePrompt.base64_data`** [L291-293]: `def base64_data(self)`
- **class `MockTextGenerationAdapter(TextGenerationAdapter)`** [L296-308] - No network, no secret needed. Conspicuous non-Hebrew placeholder, never a real translation.
- **method `MockTextGenerationAdapter.generate`** [L299-308]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **class `OpenAITextGenerationAdapter(TextGenerationAdapter)`** [L311-464] - Real calls only via the official OpenAI Python SDK, imported lazily.
- **method `OpenAITextGenerationAdapter.__init__`** [L320-335]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, reasoning=None, timeout=None, api_key=None, max_wall_seconds=3600) -> None`
- **method `OpenAITextGenerationAdapter._build_client`** [L337-355]: `def _build_client(self)`
- **method `OpenAITextGenerationAdapter._reasoning_effort`** [L357-364]: `def _reasoning_effort(self, model)`
- **method `OpenAITextGenerationAdapter.generate`** [L366-464]: `def generate(self, prompt_text: str, model: str) -> TextGenerationResult`
- **function `_anthropic_text`** [L467-473]: `def _anthropic_text(response)`
- **function `_anthropic_usage`** [L476-515]: `def _anthropic_usage(response)` - Normalize Anthropic usage: `input` is the uncached-plus-cache total
- **class `AnthropicTextGenerationAdapter(TextGenerationAdapter)`** [L518-615] - Anthropic Messages adapter behind the shared result boundary.
- **method `AnthropicTextGenerationAdapter.__init__`** [L521-530]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, timeout=None, api_key=None, max_wall_seconds=3600)`
- **method `AnthropicTextGenerationAdapter._build_client`** [L532-549]: `def _build_client(self)`
- **method `AnthropicTextGenerationAdapter.generate`** [L551-615]: `def generate(self, prompt_text, model)`
- **function `_chat_text`** [L618-623]: `def _chat_text(response)`
- **function `_chat_finish_reason`** [L626-630]: `def _chat_finish_reason(response)`
- **function `_chat_usage`** [L633-639]: `def _chat_usage(response)`
- **class `OpenAICompatibleTextGenerationAdapter(TextGenerationAdapter)`** [L642-706] - DeepSeek and explicitly configured OpenAI-compatible chat endpoints.
- **method `OpenAICompatibleTextGenerationAdapter.__init__`** [L645-651]: `def __init__(self, client=None, provider_definition=None, max_output_tokens=None, timeout=None, api_key=None)`
- **method `OpenAICompatibleTextGenerationAdapter._build_client`** [L653-668]: `def _build_client(self)`
- **method `OpenAICompatibleTextGenerationAdapter.generate`** [L670-706]: `def generate(self, prompt_text, model)`
- **function `_default_provider`** [L709-715]: `def _default_provider(provider)`
- **function `build_translation_adapter`** [L718-749]: `def build_translation_adapter(provider: str, model: str, client=None, provider_definition=None, max_output_tokens=None, reasoning=None, timeout=None, api_key=None) -> TextGenerationAdapter` - Build exactly the configured adapter; never substitutes a fallback.

