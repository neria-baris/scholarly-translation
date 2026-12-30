# `tests/_chapter_pipeline_reference.py`

- Source: [tests/_chapter_pipeline_reference.py](../../../../tests/_chapter_pipeline_reference.py)
- Kind: python
- Lines: 738

## Module docstring

> FROZEN reference copy of the pre-LONG-DOCS planner (regression oracle). Do not edit.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import context_strategy` -> [scholarly_translation/translate/context_strategy.py](../scholarly_translation/translate/context_strategy.py.md) (line 7, via unique basename)
- `from scholarly_translation.core import document_state` -> [scholarly_translation/core/document_state.py](../scholarly_translation/core/document_state.py.md) (line 8, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../scholarly_translation/review/review_qa.py.md) (line 9, via unique basename)
- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../scholarly_translation/core/formal_checks.py.md) (line 10, via unique basename)
- `from scholarly_translation.review.semantic_review import detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](../scholarly_translation/review/semantic_review.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.glossary import resolve_applicable, validate_glossary` -> [scholarly_translation/translate/glossary.py](../scholarly_translation/translate/glossary.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.adapter import CacheablePrompt, TextGenerationResult, build_translation_adapter, OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../scholarly_translation/models/adapter.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration, ModelConfigError` -> [scholarly_translation/models/config.py](../scholarly_translation/models/config.py.md) (line 14, via unique basename)
- `from scholarly_translation.budget.runtime_controls import PersistentBudget, RuntimeCache, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../scholarly_translation/budget/runtime_controls.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../scholarly_translation/core/source_reading.py.md) (line 16, via unique basename)
- `from scholarly_translation.budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../scholarly_translation/budget/token_counting.py.md) (line 17, via unique basename)
- `from scholarly_translation.models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../scholarly_translation/models/catalog.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate.translation_profiles import style_profile_text, SUPPORTED_PROFILE_IDS, PROMPT_VERSIONS, CONFIG_VERSIONS` -> [scholarly_translation/translate/translation_profiles.py](../scholarly_translation/translate/translation_profiles.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal, step_identity` -> [scholarly_translation/core/work_journal.py](../scholarly_translation/core/work_journal.py.md) (line 20, via unique basename)
- `from scholarly_translation.models.catalog import resolve` -> [scholarly_translation/models/catalog.py](../scholarly_translation/models/catalog.py.md) (line 92, via unique basename) (inside a function)
- `from scholarly_translation.translate.chapter_pipeline import _filler` -> [scholarly_translation/translate/chapter_pipeline.py](../scholarly_translation/translate/chapter_pipeline.py.md) (line 104, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentJobs` -> [scholarly_translation/translate/document_draft.py](../scholarly_translation/translate/document_draft.py.md) (line 515, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `dataclasses` (lines 6)
- `json` (lines 3)
- `math` (lines 4)
- `re` (lines 5)
- `types` (lines 496)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/translate/test_long_docs_planner.py](translate/test_long_docs_planner.py.md) (line 13, import)

## Top-level constants

- `ENVELOPE_TOKENS`
- `HEBREW_EXPANSION_HYPOTHESIS`
- `MAX_ATTEMPTS_PER_QA_GROUP`
- `_HEBREW_RE`
- `_MATERIAL_SEVERITIES`

## Classes and functions

- **class `ChapterPipelineError(ValueError)`** [L28-29]
- **class `PipelinePaused(ChapterPipelineError)`** [L31-32]
- **function `_require`** [L34-36]: `def _require(condition, message)`
- **function `estimate_output_token_cap`** [L38-39]: `def estimate_output_token_cap(source_chars)`
- **function `_units_by_id`** [L41-42]: `def _units_by_id(structure)`
- **function `_prefix`** [L44-57]: `def _prefix(structure, glossary, ids, profile)`
- **function `build_batch_translation_prompt`** [L59-70]: `def build_batch_translation_prompt(structure, glossary, unit_ids, profile_id, document_state=None, source_unit_ids=None)`
- **function `_translation_cap`** [L72-75]: `def _translation_cap(units)`
- **function `_review_cap`** [L77-79]: `def _review_cap(selection, count=1)`
- **function `_fits`** [L81-85]: `def _fits(prompt, selection, cap)`
- **function `_resolve_required_roles`** [L87-101]: `def _resolve_required_roles(configuration, quality)`
- **function `_synthetic_target`** [L106-107]: `def _synthetic_target(source)`
- **function `_review_request`** [L109-118]: `def _review_request(role, records, configuration, profile, cap, policy='all')`
- **function `_render_review`** [L120-127]: `def _render_review(request, role)`
- **function `_review_transport`** [L129-133]: `def _review_transport(prompt, request, role, prefix, ids)`
- **function `_quote`** [L135-150]: `def _quote(selection, definition, prompt, cap)`
- **function `_pack`** [L152-162]: `def _pack(records, fits)`
- **function `plan_chapter`** [L164-267]: `def plan_chapter(structure, glossary, unit_ids, configuration, quality, profile_id, document_state=None, headroom_fraction=None)`
- **function `estimate_preview`** [L269-270]: `def estimate_preview(*args, **kwargs)`
- **function `repartition_qa_groups`** [L272-280]: `def repartition_qa_groups(unit_records, capabilities, headroom_fraction=None)`
- **function `detect_risk_triggers`** [L282-289]: `def detect_risk_triggers(record)`
- **function `_correction_prompt`** [L291-298]: `def _correction_prompt(record, issues)`
- **function `_correction_issue_limit`** [L300-305]: `def _correction_issue_limit(record, selection, cap)`
- **function `parse_batch_translation_response`** [L308-352]: `def parse_batch_translation_response(raw_text, expected_unit_ids)` - Strict JSON-array parse: rejects missing/duplicate/unknown/out-of-order
- **function `_state_candidates_from_chapter_qa`** [L357-378]: `def _state_candidates_from_chapter_qa(proposed_updates, *, document_id, chapter_node_id, unit_ids, source_chapter)` - Adapt review_qa's grounded ``proposed_state_updates`` into
- **class `ResolvedCall`** [L384-390] decorators: @dataclass(frozen=True)
- **function `_raw`** [L392-393]: `def _raw(result)`
- **function `_controlled`** [L395-461]: `def _controlled(job_id, role, stage, prompt, configuration, cap, store, journal, hard_list_usd, max_calls, shared_output_cap, validator, dependencies, adapter_factory=None, protect_tail_usd=0.0)`
- **function `dispatch_batch_translation`** [L463-472]: `def dispatch_batch_translation(job_id, structure, glossary, unit_ids, profile_id, configuration, store, journal, hard_list_usd, max_calls, call_output_cap, shared_output_cap, qa_tail_usd=0.0, document_state=None, adapter_factory=None, source_unit_ids=None)`
- **function `_run_review`** [L474-489]: `def _run_review(job_id, role, records, configuration, profile, store, journal, hard_list_usd, max_calls, shared_output_cap, adapter_factory, prefix, tail, stage='pass', policy='all')`
- **function `_resolved_review_prompt`** [L491-503]: `def _resolved_review_prompt(request, role, records, prefix)`
- **function `_issue_unit`** [L505-512]: `def _issue_unit(issue, records)`
- **function `execute_document_chapters`** [L514-738]: `def execute_document_chapters(job, structure, glossary, units, configuration, store, folder, persist, adapter_factory=None)`

