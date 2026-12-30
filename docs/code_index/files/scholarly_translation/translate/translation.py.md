# `scholarly_translation/translate/translation.py`

- Source: [scholarly_translation/translate/translation.py](../../../../../scholarly_translation/translate/translation.py)
- Kind: python
- Lines: 906

## Module docstring

> Gate 7: smallest source-bound scholarly translation job.

## Imports

### Internal (repo files)

- `from . import context_strategy` -> [scholarly_translation/translate/context_strategy.py](context_strategy.py.md) (line 19, via relative)
- `from ..core import document_state` -> [scholarly_translation/core/document_state.py](../core/document_state.py.md) (line 20, via relative)
- `from ..budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 21, via relative)
- `from ..core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 22, via relative)
- `from .glossary import GlossaryError, effective_fingerprint, resolve_applicable, validate_glossary` -> [scholarly_translation/translate/glossary.py](glossary.py.md) (line 23, via relative)
- `from ..models.adapter import OPENAI_MAX_OUTPUT_TOKENS, PRICING_VERSION, RATES_PER_MILLION, OpenAIConfigurationError, build_translation_adapter, compute_estimate, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 24, via relative)
- `from ..models.config import ModelCapabilities, ModelConfiguration, ProviderDefinition` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 33, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 34, via relative)
- `from ..core.source_reading import StructureError, fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 35, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 36, via relative)
- `from .translation_profiles import CONFIG_VERSIONS, PROMPT_VERSIONS, ProfileError, SUPPORTED_PROFILE_IDS, render_prompt, style_profile_text, validate_approved_decisions, validate_local_state, validate_source_context` -> [scholarly_translation/translate/translation_profiles.py](translation_profiles.py.md) (line 37, via relative)
- `from ..models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 901, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `dataclasses` (lines 16)
- `datetime` (lines 17)
- `json` (lines 12)
- `math` (lines 13)
- `re` (lines 14)
- `time` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 626, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 601, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 632, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 639, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 689, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 41, import)
- [scholarly_translation/review/human_review.py](../review/human_review.py.md) (line 31, import)
- [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 35, import)
- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 30, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 59, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 17, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 36, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 527, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 22, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 356, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 31, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 25, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 29, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 24, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 24, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 22, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 31, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 12, import)

## Top-level constants

- `DECODING_PARAMS`
- `MAX_NEIGHBOR_CHARS`
- `MAX_PROMPT_BYTES`
- `MAX_UNIT_CHARS`
- `SCHEMA_VERSION`
- `STAGE`
- `SUPPORTED_SOURCE_LANGUAGES`
- `TARGET_LANGUAGE`
- `_STRUCTURED_OUTPUT_RE`

## Classes and functions

- **function `_parse_structured_output`** [L61-76]: `def _parse_structured_output(text)` - Split a profile-structured response into translation text and note.
- **class `TranslationRequestError(ValueError)`** [L84-85] - Invalid or unresolved translation job input; never includes source text.
- **class `TranslationBudgetError(TranslationRequestError)`** [L88-89] - The bounded live-call budget cannot authorize another attempt.
- **class `TranslationBudget`** [L92-162] - Process-local standard list-price gateway for a bounded live run.
- **method `TranslationBudget.__init__`** [L100-116]: `def __init__(self, max_calls=3, hard_list_usd=0.01, provider=None, model=None, custom_rates=None, max_prompt_bytes=None)`
- **method `TranslationBudget.reserve`** [L118-147]: `def reserve(self, prompt_text, output_cap=None)`
- **method `TranslationBudget.release_unstarted`** [L149-150]: `def release_unstarted(self)`
- **method `TranslationBudget.record`** [L152-162]: `def record(self, token_usage)`
- **function `_require`** [L165-167]: `def _require(condition, message)`
- **function `_check_prompt_fits`** [L170-191]: `def _check_prompt_fits(prompt_text, model, capabilities)` - Bound the rendered prompt before any provider call.
- **function `_build_context_and_decision`** [L194-206]: `def _build_context_and_decision(structure, unit, capabilities, headroom_fraction)` - Shared Session D context resolution for ``build_context`` and
- **function `_resolve_document_state`** [L209-223]: `def _resolve_document_state(document_state, structure)` - Validate an optional Session D persistent document-state store and
- **function `build_context`** [L226-242]: `def build_context(structure, unit, capabilities=None, headroom_fraction=None)` - Session D context selection for ``unit``.
- **function `_render_prompt`** [L245-291]: `def _render_prompt(profile_id, segments, source_language, applicable_rules, approved_decisions, local_state, source_context, persistent_state_text='')` - Render the layered prompt. `persistent_state_text` (Session D
- **function `compute_cache_key`** [L294-335]: `def compute_cache_key(*, profile_id, pdf_hash, source_uri, document_id, reading_id, reading_version, reading_text_hash, unit_id, unit_version, source_char_start, source_char_end, unit_text_hash, neighbor_fingerprint, policy_fingerprint, provider, model, prompt_version, config_version, decoding_params, caller_context_fingerprint='', context_policy_version=context_strategy.CONTEXT_POLICY_VERSION, context_mode='bounded_fallback', document_state_version=0, document_state_fingerprint='')` - Deterministic cache identity bound to exact source/policy/provider/config.
- **class `TranslationRequest`** [L339-449] decorators: @dataclass(frozen=True) - Resolved, provider-independent translation job. Not yet a result.
- **method `TranslationRequest.to_metadata_dict`** [L389-449]: `def to_metadata_dict(self) -> dict`
- **function `build_translation_request`** [L452-585]: `def build_translation_request(structure, glossary, unit_id, profile_id, provider, model, provider_definition=None, capabilities=None, approved_decisions=None, local_state=None, source_context=None, context_headroom_fraction=None, document_state=None) -> TranslationRequest` - Validate and resolve a translation job before any network call.
- **function `build_translation_request_for_role`** [L588-604]: `def build_translation_request_for_role(structure, glossary, unit_id, profile_id, configuration: ModelConfiguration, role='translator', context_headroom_fraction=None, document_state=None) -> TranslationRequest` - Resolve an explicit role selection before constructing the core request.
- **function `build_whole_chapter_translation_request`** [L607-752]: `def build_whole_chapter_translation_request(structure, glossary, unit_id, profile_id, provider, model, provider_definition=None, capabilities=None, approved_decisions=None, local_state=None, source_context=None, context_headroom_fraction=None, document_state=None) -> TranslationRequest` - Session D whole-chapter comparison mode (spec section 7): translate an
- **function `run_translation`** [L755-906]: `def run_translation(request: TranslationRequest, adapter=None, budget=None, cache=None) -> dict` - Run the resolved request through a text-generation adapter and formal checks.

