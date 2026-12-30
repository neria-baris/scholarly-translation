# `scholarly_translation/review/semantic_review.py`

- Source: [scholarly_translation/review/semantic_review.py](../../../../../scholarly_translation/review/semantic_review.py)
- Kind: python
- Lines: 774

## Module docstring

> Gate 8: conditional semantic review and at most one bounded correction.

## Imports

### Internal (repo files)

- `from ..core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 24, via relative)
- `from ..models.adapter import OpenAIConfigurationError, PRICING_VERSION, RequestValidationError, TextGenerationResult, compute_estimate, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 25, via relative)
- `from ..models.config import ModelCapabilities, ModelConfiguration, ProviderDefinition` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 33, via relative)
- `from ..core.source_reading import fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 34, via relative)
- `from ..translate.translation import TranslationBudget, TranslationBudgetError, TranslationRequestError, build_translation_request` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 35, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 16)
- `dataclasses` (lines 21)
- `datetime` (lines 22)
- `json` (lines 18)
- `re` (lines 19)
- `time` (lines 20)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 757, import)
- [scholarly_translation/review/human_review.py](human_review.py.md) (line 23, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 22, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 11, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 30, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 546, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 23, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 23, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 181, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 8, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 27, import)

## Top-level constants

- `ACADEMIC_PHRASES`
- `ACADEMIC_TRIGGER_TYPES`
- `ALL_CRITIC_TRIGGER_TYPES`
- `BYPASS_TRIGGER_TYPES`
- `CORRECTABLE_TRIGGER_TYPES`
- `CRITIC_TRIGGER_TYPES`
- `HEBREW_FIX_PREFIX`
- `HEBREW_MARKERS_BY_TYPE`
- `LITERARY_TRIGGER_TYPES`
- `MAX_ACADEMIC_TRIGGERS_PER_TYPE`
- `MAX_LITERARY_TRIGGERS_PER_TYPE`
- `MOCK_CORRECTOR_MODEL`
- `MOCK_CRITIC_MODEL`
- `MODALITY_WORDS`
- `NEGATION_WORDS`
- `OCR_WARNING_TYPES`
- `QUANTIFIER_WORDS`
- `REVIEW_POLICY_VERSION`
- `SCHEMA_VERSION`
- `SEMANTIC_REVIEW_MODELS`
- `STAGE`
- `_ACADEMIC_PATTERNS`
- `_DASH_DIALOGUE_RE`
- `_EXCLAIM_RE`
- `_HEBREW_RE`
- `_ITALIC_RE`
- `_QUOTE_RES`

## Classes and functions

- **class `SemanticReviewRequestError(ValueError)`** [L150-151] - Invalid or stale review input; never includes source or draft text.
- **function `_require`** [L154-156]: `def _require(condition, message)`
- **function `_word_hits`** [L159-164]: `def _word_hits(words, text)`
- **function `_trigger`** [L167-168]: `def _trigger(trigger_type, start, end, token)`
- **function `_academic_triggers`** [L171-187]: `def _academic_triggers(text, source_language)`
- **function `_literary_triggers`** [L190-212]: `def _literary_triggers(text, source_language)`
- **function `detect_risk_triggers`** [L215-252]: `def detect_risk_triggers(unit, source_language, draft_findings, reading_origin=None, profile=None, academic=False)` - Deterministic flags only; never a semantic-error assertion by itself.
- **class `SemanticReviewRequest`** [L256-273] decorators: @dataclass(frozen=True) - Resolved, source/policy-bound review job over an immutable Gate-7 draft.
- **function `build_semantic_review_request`** [L276-374]: `def build_semantic_review_request(structure, glossary, draft, provider='mock', model=None, provider_definition=None, capabilities=None) -> SemanticReviewRequest` - Bind a Gate-7 draft to its canonical source/policy identity before any provider call.
- **function `build_semantic_review_request_for_role`** [L377-386]: `def build_semantic_review_request_for_role(structure, glossary, draft, configuration: ModelConfiguration, role='semantic_reviewer')`
- **function `_render_critic_prompt`** [L389-410]: `def _render_critic_prompt(request: SemanticReviewRequest) -> str`
- **function `_render_corrector_prompt`** [L413-432]: `def _render_corrector_prompt(request: SemanticReviewRequest, claim: dict) -> str`
- **class `FakeSemanticCritic`** [L435-459] - Offline, fake lexical-marker heuristic. No network, no semantic-truth claim.
- **method `FakeSemanticCritic.__init__`** [L438-439]: `def __init__(self, request: SemanticReviewRequest)`
- **method `FakeSemanticCritic.generate`** [L441-459]: `def generate(self, prompt_text, model) -> TextGenerationResult`
- **class `FakeSemanticCorrector`** [L462-478] - Offline, fake deterministic fix. No network, no semantic-truth claim.
- **method `FakeSemanticCorrector.__init__`** [L465-467]: `def __init__(self, request: SemanticReviewRequest, claim: dict)`
- **method `FakeSemanticCorrector.generate`** [L469-478]: `def generate(self, prompt_text, model) -> TextGenerationResult`
- **function `_heuristic_disposition`** [L481-491]: `def _heuristic_disposition(trigger_type, hebrew_text)` - Deterministic, auditable grounding check; never trusts a model claim as fact on its own.
- **function `_build_critic_adapter`** [L494-501]: `def _build_critic_adapter(request: SemanticReviewRequest)`
- **function `_build_corrector_adapter`** [L504-511]: `def _build_corrector_adapter(request: SemanticReviewRequest, claim: dict)`
- **function `_parse_and_validate_claims`** [L514-553]: `def _parse_and_validate_claims(raw_text, request: SemanticReviewRequest)` - Strict JSON and span/type validation; never silently accepts a model claim as fact.
- **function `_provider_call`** [L556-572]: `def _provider_call(call, request, prompt_text, model, budget, notices)`
- **function `_stage_cache_key`** [L575-576]: `def _stage_cache_key(request, suffix)`
- **function `_cached_provider_call`** [L579-592]: `def _cached_provider_call(cache, suffix, call, request, prompt_text, model, budget, notices)` - Reuse a prior successful raw result for this review/stage, or dispatch and cache it.
- **function `_call_record`** [L595-605]: `def _call_record(result, prompt_text, requested_provider, requested_model, provider_type, cache_hit=False)`
- **function `run_semantic_review`** [L608-774]: `def run_semantic_review(request: SemanticReviewRequest, critic=None, corrector=None, budget=None, cache=None) -> dict` - Run the conditional review workflow. Returns an unapproved schema-1 `semantic-review@1` dict.

