# `scholarly_translation/review/review_qa.py`

- Source: [scholarly_translation/review/review_qa.py](../../../../../scholarly_translation/review/review_qa.py)
- Kind: python
- Lines: 897

## Module docstring

> Session C: optional semantic review, candidate comparison and chapter QA.

## Imports

### Internal (repo files)

- `from ..models.adapter import PRICING_VERSION, TextGenerationResult, build_translation_adapter, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 34, via relative)
- `from ..core.document_state import CATEGORIES` -> [scholarly_translation/core/document_state.py](../core/document_state.py.md) (line 37, via relative)
- `from ..models.config import ModelCapabilities, ModelConfiguration, ProviderDefinition` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 38, via relative)
- `from ..core.source_reading import fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 39, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 40, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 41, via relative)
- `from ..models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 166, via relative) (inside a function)
- `from ..budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 185, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 27)
- `dataclasses` (lines 30)
- `datetime` (lines 31)
- `pathlib` (lines 32)
- `re` (lines 29)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/review/cross_chapter_qa.py](cross_chapter_qa.py.md) (line 11, import)
- [scholarly_translation/review/review_salvage.py](review_salvage.py.md) (line 15, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 14, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 59, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 9, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 16, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 17, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 10, import)
- [tests/review/test_review_qa.py](../../tests/review/test_review_qa.py.md) (line 4, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 12, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 7, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 9, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 19, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 14, import)

## Top-level constants

- `CANDIDATE_COMPARISON_PROMPT_ID`
- `CHAPTER_ISSUE_CATEGORIES`
- `CHAPTER_QA_POLICIES`
- `CHAPTER_QA_PROMPT_ID`
- `DIFFERENCE_CLASSIFICATIONS`
- `RISK_FLAG_KEYS`
- `SCHEMA_VERSION`
- `SEVERITIES`
- `STAGE_CANDIDATE_COMPARISON`
- `STAGE_CHAPTER_QA`
- `STAGE_UNIT_REVIEW`
- `STATE_UPDATE_CERTAINTIES`
- `UNIT_REVIEW_POLICIES`
- `UNIT_REVIEW_PROMPT_ID`
- `VERDICTS`
- `_ASSESSMENT_LINE_RE`
- `_CHAPTER_ISSUE_RE`
- `_DIFFERENCE_LINE_RE`
- `_HEBREW_RE`
- `_ISSUE_START_RE`
- `_OUTPUT_CONTRACTS`
- `_PROMPT_DIR`
- `_PROMPT_FILENAMES`
- `_SPAN_WRAPPERS`
- `_STATE_UPDATE_LINE_RE`
- `_UNIT_ISSUE_RE`

## Classes and functions

- **class `ReviewQARequestError(ValueError)`** [L106-107] - Invalid review/comparison/QA request. Never includes source or translation text.
- **function `_require`** [L110-112]: `def _require(condition, message)`
- **function `_require_nonempty_str`** [L115-116]: `def _require_nonempty_str(value, message)`
- **function `_require_hebrew`** [L119-122]: `def _require_hebrew(value, message)` - Nonempty text in the active target language (Hebrew unless a pack is in use).
- **function `_require_string_sequence`** [L125-127]: `def _require_string_sequence(value, message)`
- **function `_prompt_text`** [L130-132]: `def _prompt_text(prompt_id: str) -> str`
- **function `_render`** [L135-146]: `def _render(prompt_id: str, substitutions: dict) -> str`
- **function `_context_text`** [L149-152]: `def _context_text(context_segments) -> str`
- **function `_glossary_text`** [L155-158]: `def _glossary_text(glossary_decisions) -> str`
- **function `_provider_type`** [L161-162]: `def _provider_type(provider, provider_definition)`
- **function `_call_record`** [L165-181]: `def _call_record(result, prompt_text, request) -> dict`
- **function `_check_review_prompt`** [L184-192]: `def _check_review_prompt(prompt_text, request)`
- **function `_base_record`** [L195-211]: `def _base_record(stage, prompt_id, provider, model, policy, provider_definition=None, capabilities=None) -> dict`
- **class `UnitReviewRequest`** [L218-228] decorators: @dataclass(frozen=True)
- **function `build_unit_review_request`** [L231-270]: `def build_unit_review_request(source_text, translation, source_context=(), glossary_decisions=(), policy='off', risk_flags=None, provider='mock', model='mock-review-1', provider_definition=None, capabilities=None) -> UnitReviewRequest`
- **function `build_unit_review_request_for_role`** [L273-283]: `def build_unit_review_request_for_role(source_text, translation, configuration: ModelConfiguration, source_context=(), glossary_decisions=(), policy='off', risk_flags=None) -> UnitReviewRequest`
- **function `_unit_review_is_risky`** [L286-290]: `def _unit_review_is_risky(risk_flags: dict) -> bool`
- **function `_unwrap_once`** [L307-313]: `def _unwrap_once(text)`
- **function `_unwrap`** [L316-322]: `def _unwrap(text)`
- **function `_json_unescaped`** [L325-327]: `def _json_unescaped(text)` - ``text`` with the JSON string escapes a model copies from a JSON-quoted source.
- **function `ground_span`** [L330-342]: `def ground_span(span, *texts)` - The span as it literally occurs in one of ``texts``: exact first, else after
- **function `_issue_slices`** [L348-354]: `def _issue_slices(block, matches)` - (match, stray) per structured issue; ``stray`` is any non-blank text between this
- **function `_malformed_issues`** [L357-359]: `def _malformed_issues(block, matches)` - How many numbered issues of ``block`` do not have the required fields.
- **function `_parse_unit_review_response`** [L362-404]: `def _parse_unit_review_response(raw_text, request: UnitReviewRequest)`
- **function `run_unit_review`** [L407-474]: `def run_unit_review(request: UnitReviewRequest, generate=None) -> dict` - Run the unit-review workflow. Returns an unapproved schema-1 `unit-review@1` dict.
- **class `CandidateComparisonRequest`** [L481-489] decorators: @dataclass(frozen=True)
- **function `build_candidate_comparison_request`** [L492-522]: `def build_candidate_comparison_request(source_text, candidates, source_context=(), glossary_decisions=(), provider='mock', model='mock-review-1', provider_definition=None, capabilities=None) -> CandidateComparisonRequest`
- **function `build_candidate_comparison_request_for_role`** [L525-535]: `def build_candidate_comparison_request_for_role(source_text, candidates, configuration: ModelConfiguration, source_context=(), glossary_decisions=()) -> CandidateComparisonRequest`
- **function `_candidates_text`** [L538-539]: `def _candidates_text(candidates) -> str`
- **function `_parse_section`** [L546-551]: `def _parse_section(raw_text, header, next_headers)`
- **function `_parse_candidate_comparison_response`** [L554-621]: `def _parse_candidate_comparison_response(raw_text, request: CandidateComparisonRequest)`
- **function `run_candidate_comparison`** [L624-676]: `def run_candidate_comparison(request: CandidateComparisonRequest, generate=None) -> dict` - Run the candidate-comparison workflow. Returns an unapproved schema-1 `candidate-comparison@1` dict.
- **class `ChapterQARequest`** [L683-693] decorators: @dataclass(frozen=True)
- **function `build_chapter_qa_request`** [L696-721]: `def build_chapter_qa_request(source_chapter, hebrew_chapter, profile='', glossary_decisions=(), policy='off', provider='mock', model='mock-review-1', provider_definition=None, capabilities=None, book_notebook='') -> ChapterQARequest`
- **function `build_chapter_qa_request_for_role`** [L724-735]: `def build_chapter_qa_request_for_role(source_chapter, hebrew_chapter, configuration: ModelConfiguration, profile='', glossary_decisions=(), policy='off', book_notebook='') -> ChapterQARequest`
- **function `_parse_state_updates_block`** [L751-776]: `def _parse_state_updates_block(block, source_chapter)` - Proposed state items, one per line. A malformed, non-allowlisted, ``established``
- **function `_parse_chapter_qa_response`** [L779-825]: `def _parse_chapter_qa_response(raw_text, request: ChapterQARequest)`
- **function `run_chapter_qa`** [L828-897]: `def run_chapter_qa(request: ChapterQARequest, generate=None) -> dict` - Run the chapter-level QA workflow. Returns an unapproved schema-1 `chapter-qa@1` dict.

