# `scholarly_translation/review/review_qa.py`

- Source: [scholarly_translation/review/review_qa.py](../../../../../scholarly_translation/review/review_qa.py)
- Kind: python
- Lines: 704

## Module docstring

> Session C: optional semantic review and chapter QA.

## Imports

### Internal (repo files)

- `from ..models.adapter import PRICING_VERSION, TextGenerationResult, build_translation_adapter, estimate_model_cost` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 31, via relative)
- `from ..core.document_state import CATEGORIES` -> [scholarly_translation/core/document_state.py](../core/document_state.py.md) (line 34, via relative)
- `from ..models.config import ModelCapabilities, ModelConfiguration, ProviderDefinition` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 35, via relative)
- `from ..core.source_reading import fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 36, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 37, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 38, via relative)
- `from ..models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 146, via relative) (inside a function)
- `from ..budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 165, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 24)
- `dataclasses` (lines 27)
- `datetime` (lines 28)
- `pathlib` (lines 29)
- `re` (lines 26)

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
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 20, import)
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

- `CHAPTER_ISSUE_CATEGORIES`
- `CHAPTER_QA_POLICIES`
- `CHAPTER_QA_PROMPT_ID`
- `MAX_LEFT_OUT`
- `RISK_FLAG_KEYS`
- `SCHEMA_VERSION`
- `SEVERITIES`
- `STAGE_CHAPTER_QA`
- `STAGE_UNIT_REVIEW`
- `STATE_UPDATE_CERTAINTIES`
- `UNIT_REVIEW_POLICIES`
- `UNIT_REVIEW_PROMPT_ID`
- `VERDICTS`
- `_BROKEN_WORD`
- `_CHAPTER_ISSUE_RE`
- `_ELLIPSIS_RE`
- `_ISSUE_START_RE`
- `_OUTPUT_CONTRACTS`
- `_PROMPT_DIR`
- `_PROMPT_FILENAMES`
- `_SPAN_WRAPPERS`
- `_STATE_UPDATE_LINE_RE`
- `_UNIT_ISSUE_RE`

## Classes and functions

- **class `ReviewQARequestError(ValueError)`** [L86-87] - Invalid review/QA request. Never includes source or translation text.
- **function `_require`** [L90-92]: `def _require(condition, message)`
- **function `_require_nonempty_str`** [L95-96]: `def _require_nonempty_str(value, message)`
- **function `_require_hebrew`** [L99-102]: `def _require_hebrew(value, message)` - Nonempty text in the active target language (Hebrew unless a pack is in use).
- **function `_require_string_sequence`** [L105-107]: `def _require_string_sequence(value, message)`
- **function `_prompt_text`** [L110-112]: `def _prompt_text(prompt_id: str) -> str`
- **function `_render`** [L115-126]: `def _render(prompt_id: str, substitutions: dict) -> str`
- **function `_context_text`** [L129-132]: `def _context_text(context_segments) -> str`
- **function `_glossary_text`** [L135-138]: `def _glossary_text(glossary_decisions) -> str`
- **function `_provider_type`** [L141-142]: `def _provider_type(provider, provider_definition)`
- **function `_call_record`** [L145-161]: `def _call_record(result, prompt_text, request) -> dict`
- **function `_check_review_prompt`** [L164-172]: `def _check_review_prompt(prompt_text, request)`
- **function `_base_record`** [L175-191]: `def _base_record(stage, prompt_id, provider, model, policy, provider_definition=None, capabilities=None) -> dict`
- **class `UnitReviewRequest`** [L198-208] decorators: @dataclass(frozen=True)
- **function `build_unit_review_request`** [L211-250]: `def build_unit_review_request(source_text, translation, source_context=(), glossary_decisions=(), policy='off', risk_flags=None, provider='mock', model='mock-review-1', provider_definition=None, capabilities=None) -> UnitReviewRequest`
- **function `build_unit_review_request_for_role`** [L253-263]: `def build_unit_review_request_for_role(source_text, translation, configuration: ModelConfiguration, source_context=(), glossary_decisions=(), policy='off', risk_flags=None) -> UnitReviewRequest`
- **function `_unit_review_is_risky`** [L266-270]: `def _unit_review_is_risky(risk_flags: dict) -> bool`
- **function `_unwrap_once`** [L287-293]: `def _unwrap_once(text)`
- **function `_unwrap`** [L296-302]: `def _unwrap(text)`
- **function `_json_unescaped`** [L305-307]: `def _json_unescaped(text)` - ``text`` with the JSON string escapes a model copies from a JSON-quoted source.
- **function `_loose_find`** [L316-326]: `def _loose_find(span, text)` - The part of ``text`` that ``span`` cites with other line breaks or letter case, or with
- **function `ground_span`** [L329-344]: `def ground_span(span, *texts)` - The span as it literally occurs in one of ``texts``: exact first, else after
- **function `_changes_nothing`** [L347-350]: `def _changes_nothing(correction, span, cited)` - The correction repeats the span, as it stands in the text or as the model cited it.
- **function `_issue_slices`** [L356-362]: `def _issue_slices(block, matches)` - (match, stray) per structured issue; ``stray`` is any non-blank text between this
- **function `_malformed_issues`** [L365-367]: `def _malformed_issues(block, matches)` - How many numbered issues of ``block`` do not have the required fields.
- **function `_parse_unit_review_response`** [L370-413]: `def _parse_unit_review_response(raw_text, request: UnitReviewRequest)`
- **function `run_unit_review`** [L416-483]: `def run_unit_review(request: UnitReviewRequest, generate=None) -> dict` - Run the unit-review workflow. Returns an unapproved schema-1 `unit-review@1` dict.
- **class `ChapterQARequest`** [L490-500] decorators: @dataclass(frozen=True)
- **function `build_chapter_qa_request`** [L503-528]: `def build_chapter_qa_request(source_chapter, hebrew_chapter, profile='', glossary_decisions=(), policy='off', provider='mock', model='mock-review-1', provider_definition=None, capabilities=None, book_notebook='') -> ChapterQARequest`
- **function `build_chapter_qa_request_for_role`** [L531-542]: `def build_chapter_qa_request_for_role(source_chapter, hebrew_chapter, configuration: ModelConfiguration, profile='', glossary_decisions=(), policy='off', book_notebook='') -> ChapterQARequest`
- **function `_parse_state_updates_block`** [L558-583]: `def _parse_state_updates_block(block, source_chapter)` - Proposed state items, one per line. A malformed, non-allowlisted, ``established``
- **function `_parse_chapter_qa_response`** [L586-632]: `def _parse_chapter_qa_response(raw_text, request: ChapterQARequest)`
- **function `run_chapter_qa`** [L635-704]: `def run_chapter_qa(request: ChapterQARequest, generate=None) -> dict` - Run the chapter-level QA workflow. Returns an unapproved schema-1 `chapter-qa@1` dict.

