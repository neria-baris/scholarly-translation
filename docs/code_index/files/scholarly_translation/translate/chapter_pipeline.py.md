# `scholarly_translation/translate/chapter_pipeline.py`

- Source: [scholarly_translation/translate/chapter_pipeline.py](../../../../../scholarly_translation/translate/chapter_pipeline.py)
- Kind: python
- Lines: 2348

## Module docstring

> Chapter planning and bounded, journalled execution. All outputs are drafts.

## Imports

### Internal (repo files)

- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 11, via relative)
- `from . import context_strategy` -> [scholarly_translation/translate/context_strategy.py](context_strategy.py.md) (line 12, via relative)
- `from ..core import document_state` -> [scholarly_translation/core/document_state.py](../core/document_state.py.md) (line 13, via relative)
- `from ..review import review_qa` -> [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 14, via relative)
- `from ..core import article_layout` -> [scholarly_translation/core/article_layout.py](../core/article_layout.py.md) (line 15, via relative)
- `from ..review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../review/cross_chapter_qa.py.md) (line 16, via relative)
- `from . import name_table` -> [scholarly_translation/translate/name_table.py](name_table.py.md) (line 17, via relative)
- `from . import user_glossary` -> [scholarly_translation/translate/user_glossary.py](user_glossary.py.md) (line 18, via relative)
- `from ..core.formal_checks import has_translatable_words, run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 19, via relative)
- `from ..review.output_checks import NOTE_ONLY_TYPES, run_output_checks` -> [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 20, via relative)
- `from ..sources.epub_archive import MATH_CLOSE, MATH_OPEN` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 21, via relative)
- `from ..review.semantic_review import detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 22, via relative)
- `from .glossary import validate_glossary` -> [scholarly_translation/translate/glossary.py](glossary.py.md) (line 23, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 24, via relative)
- `from ..models.adapter import CacheablePrompt, TextGenerationResult, build_translation_adapter, OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 25, via relative)
- `from ..models.config import ModelConfiguration, ModelConfigError` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 26, via relative)
- `from .translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](translation.py.md) (line 27, via relative)
- `from ..budget.runtime_controls import PersistentBudget, RuntimeCache, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 28, via relative)
- `from ..core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 29, via relative)
- `from ..budget.token_counting import count_tokens, upper_bound_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 30, via relative)
- `from ..models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 31, via relative)
- `from ..models.timing import TIMING_VERSION, planned_seconds` -> [scholarly_translation/models/timing.py](../models/timing.py.md) (line 32, via relative)
- `from ..budget.reasoning_budget import review_output_cap, review_reasoning_headroom, REVIEW_CAP_VERSION` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 33, via relative)
- `from .translation_profiles import style_profile_text, SUPPORTED_PROFILE_IDS, PROMPT_VERSIONS, CONFIG_VERSIONS` -> [scholarly_translation/translate/translation_profiles.py](translation_profiles.py.md) (line 34, via relative)
- `from ..core.work_journal import WorkJournal, step_identity` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 35, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 36, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 37, via relative)
- `from ..models.catalog import resolve` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 447, via relative) (inside a function)
- `from ..core.document_structure import DEFAULT_MAX_UNIT_WORDS` -> [scholarly_translation/core/document_structure.py](../core/document_structure.py.md) (line 1577, via relative) (inside a function)
- `from .document_draft import chapter_groups` -> [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 2044, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `collections` (lines 8)
- `dataclasses` (lines 9)
- `hashlib` (lines 3)
- `json` (lines 4)
- `math` (lines 5)
- `pathlib` (lines 10)
- `re` (lines 6)
- `time` (lines 7)
- `types` (lines 1610, 2013)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 31, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 526, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 789, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 14, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 39, import)
- [scholarly_translation/translate/job_blocks.py](job_blocks.py.md) (line 14, import)
- [scholarly_translation/translate/job_blocks.py](job_blocks.py.md) (line 15, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 330, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 104, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 10, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 11, import)
- [tests/models/test_timing.py](../../tests/models/test_timing.py.md) (line 11, import)
- [tests/review/test_cross_review_action.py](../../tests/review/test_cross_review_action.py.md) (line 11, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 11, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 11, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 17, import)
- [tests/translate/test_chapter_pipeline.py](../../tests/translate/test_chapter_pipeline.py.md) (line 10, import)
- [tests/translate/test_chapter_pipeline.py](../../tests/translate/test_chapter_pipeline.py.md) (line 11, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 10, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 17, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 12, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 16, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 17, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 12, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 12, import)
- [tests/translate/test_planner_fillers.py](../../tests/translate/test_planner_fillers.py.md) (line 4, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 6, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 16, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 13, import)
- [tests/ui/test_automation_2_contract.py](../../tests/ui/test_automation_2_contract.py.md) (line 7, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 10, import)

## Top-level constants

- `BOOK_NOTEBOOK_TOKEN_BUDGET`
- `BRIDGE_CHARS`
- `CROSS_QA_SKIPPED_NOTE`
- `DEFAULT_STORY_WORDS`
- `ENVELOPE_TOKENS`
- `HEBREW_EXPANSION_HYPOTHESIS`
- `KEEPER_MAX_OUTPUT_TOKENS`
- `KEEPER_PARTIAL_NOTE`
- `KEEPER_ROLES`
- `KEEPER_SKIPPED_NOTE`
- `KEEPER_SOURCE_REFERENCE`
- `KEEPER_TOO_LARGE_NOTE`
- `MAX_ATTEMPTS_PER_QA_GROUP`
- `MAX_CHAPTER_SOURCE_CHARS`
- `MIN_UNIT_POLICY_WORDS`
- `NAMES_TOKEN_BUDGET`
- `NAME_CONFLICT_NOTE`
- `NAME_SOURCE_CHUNK_TOKENS`
- `NAME_TABLE_OUTPUT_TOKENS`
- `NAME_TABLE_SKIPPED_NOTE`
- `NOTEBOOK_QA_STATE_RULE`
- `NOTE_MARK_RULE`
- `NOTE_UNIT_RULE`
- `OUTPUT_FOCUS_TYPES`
- `QA_ALWAYS_APPLIED_CATEGORIES`
- `QA_AUTO_CORRECT_CATEGORIES`
- `REVIEW_FOCUS_TEXT`
- `SHORT_UNIT_WORDS`
- `SPLIT_UNIT_RULE`
- `UNIT_NAMES_TOKEN_BUDGET`
- `UNIT_NOTEBOOK_TOKEN_BUDGET`
- `UNIT_POLICY_CHARS_PER_WORD`
- `VALIDATOR_CODE`
- `_ARRAY_START_RE`
- `_CHAPTER_NOTE_EXCEPTIONS`
- `_CHECK_RESOLVERS`
- `_CROSS_QA_STAGE`
- `_HEBREW_RE`
- `_ITEM_PUNCTUATION`
- `_KEEPER_STAGE`
- `_MATERIAL_SEVERITIES`
- `_MATH_TOKEN_RE`
- `_NAME_TABLE_STAGE`
- `_OMIT_MARKER`
- `_PIECE_JOIN_SLACK`
- `_PREFIX_MID`
- `_QA_STATE_SECTION_RE`
- `_QA_TEMPLATE_RESERVE_TOKENS`
- `_SPLIT_COUNT_CHARS`
- `_TOKEN_CACHE`
- `_TOKEN_CACHE_CHARS`
- `_TOKEN_CACHE_LIMIT_CHARS`
- `_UNIT_SLACK_TOKENS`
- `_VALIDATED`

## Classes and functions

- **function `_package_code_fingerprint`** [L52-57]: `def _package_code_fingerprint()`
- **function `_material_findings`** [L64-67]: `def _material_findings(findings)`
- **function `_check_terms`** [L71-84]: `def _check_terms(structure, glossary, unit_id)` - Approved glossary terms of one unit for the deterministic checks ([] when unavailable).
- **function `_unit_findings`** [L86-103]: `def _unit_findings(source, target, language, job=None, structure=None, glossary=None, unit_id=None)` - Formal findings for a unit, each proper-name candidate kept once per token, then the
- **function `_corrects_automatically`** [L105-109]: `def _corrects_automatically(issue)` - Unit-review issues have no category; chapter-QA issues do. The cross-chapter QA rule,
- **function `_applies_automatically`** [L111-114]: `def _applies_automatically(issue)` - Unit-review and chapter-QA issues the chapter correction sends to the translator.
- **function `_issue_key`** [L116-117]: `def _issue_key(issue)`
- **function `_text_at_review`** [L119-122]: `def _text_at_review(record)` - The text unit reviews and chapter QA saw: they run before any correction.
- **function `_issue_still_present`** [L124-129]: `def _issue_still_present(issue, record)` - False once a later correction or edit rewrote the span the issue cites.
- **function `_sent_issue_keys`** [L131-137]: `def _sent_issue_keys(record, located)`
- **function `_chapter_issue_plan`** [L139-171]: `def _chapter_issue_plan(job, key, records, chapter)` - Pure. ``({unit_id: (issues to send, keys already sent)}, exceptions)`` for one chapter's
- **function `review_suggestions`** [L173-189]: `def review_suggestions(job)` - ``{chapter index: unit count}``: finished chapters whose stored reviews hold suggestions
- **function `enable_review_suggestions`** [L193-206]: `def enable_review_suggestions(job)` - Reopen the finished chapters with unsent review suggestions; the normal resume corrects
- **class `ChapterPipelineError(ValueError)`** [L208-209]
- **class `PipelinePaused(ChapterPipelineError)`** [L211-212]
- **function `_require`** [L214-216]: `def _require(condition, message)`
- **function `estimate_output_token_cap`** [L218-219]: `def estimate_output_token_cap(source_chars)`
- **function `_units_by_id`** [L221-222]: `def _units_by_id(structure)`
- **function `_tok`** [L236-246]: `def _tok(text, model=None)`
- **function `_ub`** [L249-263]: `def _ub(text, model=None)` - ``_tok(text, model)['upper_bound']`` without encoding text whose bound is the byte bound.
- **function `_count_prompt`** [L266-274]: `def _count_prompt(prompt, model=None)` - Same contract as ``count_tokens`` (``upper_bound`` never below the exact
- **function `_prompt_ub`** [L277-281]: `def _prompt_ub(prompt, model=None)` - ``_count_prompt(prompt, model)['upper_bound']``, counted the same way through ``_ub``.
- **class `_TermResolver`** [L284-347] - Per-plan terminology resolution with the semantics of
- **method `_TermResolver.__init__`** [L289-308]: `def __init__(self, structure, glossary, structure_fingerprint=None, glossary_fingerprint=None)`
- **method `_TermResolver.unit`** [L310-312]: `def unit(self, uid)`
- **method `_TermResolver.line`** [L314-319]: `def line(self, uid)`
- **method `_TermResolver.terms`** [L321-347]: `def terms(self, uid)` - Effective approved rules for one unit as ``[(rule_id, term_dict)]``.
- **function `_prefix_head`** [L352-354]: `def _prefix_head(language, profile)`
- **function `_prefix`** [L356-365]: `def _prefix(structure, glossary, ids, profile, _resolver=None)`
- **function `_batch_suffix`** [L367-378]: `def _batch_suffix(unit_ids, document_state)`
- **function `build_batch_translation_prompt`** [L389-405]: `def build_batch_translation_prompt(structure, glossary, unit_ids, profile_id, document_state=None, source_unit_ids=None, _resolver=None, _prefix_text=None)`
- **function `_envelope_tokens`** [L407-408]: `def _envelope_tokens(unit_id)`
- **function `_translation_cap`** [L410-412]: `def _translation_cap(units)`
- **function `_review_cap`** [L414-416]: `def _review_cap(selection, count=1)`
- **function `_unit_review_cap`** [L418-420]: `def _unit_review_cap(selection, record)`
- **function `_short_unit`** [L424-429]: `def _short_unit(record)` - Headings and labels (at most three words; a Japanese character counts as a word):
- **function `_fits`** [L436-440]: `def _fits(prompt, selection, cap)`
- **function `_resolve_required_roles`** [L442-456]: `def _resolve_required_roles(configuration, quality)`
- **function `_dummy_target`** [L458-461]: `def _dummy_target()` - One target-script letter for planner placeholders (Hebrew: alef).
- **function `_synthetic_target`** [L463-468]: `def _synthetic_target(source)`
- **function `_review_request`** [L470-480]: `def _review_request(role, records, configuration, profile, cap, policy='all', book_notebook='')`
- **function `_render_review`** [L482-497]: `def _render_review(request, role, unit_notebook='')`
- **function `_review_focus`** [L527-532]: `def _review_focus(flag_types)`
- **function `_review_transport`** [L534-538]: `def _review_transport(prompt, request, role, prefix, ids)`
- **function `_quote`** [L540-555]: `def _quote(selection, definition, prompt, cap)`
- **function `_pack_fast`** [L557-609]: `def _pack_fast(items, weights, verdict, exact_fits, message='one semantic unit cannot fit this role including prompt and output')` - Greedy contiguous packing with the same decisions as exact repacking.
- **function `_verdict_for`** [L612-623]: `def _verdict_for(selection, base_tokens, base_bytes, cap_of)`
- **function `_translation_cap_of`** [L625-626]: `def _translation_cap_of(size, sums)`
- **function `_terms_piece`** [L628-630]: `def _terms_piece(resolver, uid)`
- **function `_translation_weights`** [L632-645]: `def _translation_weights(units, model, resolver, full)`
- **function `_translation_base`** [L647-655]: `def _translation_base(selection, units, resolver, profile_id, document_state, full, full_prefix)`
- **function `_full_reading_fits`** [L657-673]: `def _full_reading_fits(units, translator, resolver, full_prefix, document_state, translation_prompt)` - ``all(_fits(prompt([u])) for u in units)`` without rendering and counting
- **function `_pack_translation`** [L675-680]: `def _pack_translation(units, translator, resolver, profile_id, document_state, full, full_prefix, translation_prompt)`
- **function `_pack_qa`** [L682-715]: `def _pack_qa(records, qa_selection, configuration, profile_id, resolver, full_prefix, qa_prompt, book_notebook='')`
- **function `is_notebook_job`** [L741-743]: `def is_notebook_job(job)` - Single predicate: jobs planned with a book notebook; legacy jobs keep document_state.
- **function `resolve_keeper_role`** [L745-752]: `def resolve_keeper_role(configuration)`
- **function `keeper_output_cap`** [L754-759]: `def keeper_output_cap(selection, override=None)` - Keeper output bound; ``override`` is a user decision (job setting) that may
- **function `_middle_trim`** [L761-766]: `def _middle_trim(text, limit)`
- **function `_bounded_keeper_prompt`** [L768-780]: `def _bounded_keeper_prompt(source, hebrew, excerpt, chapter_index, profile_id, selection, cap, story_words=DEFAULT_STORY_WORDS, names_text='')` - Keeper prompt that fits the keeper role; the middle of the chapter source and
- **function `notebook_budget`** [L782-784]: `def notebook_budget(selection)` - Notebook excerpt budget: up to 60000 tokens, at most 1/10 of the role's usable context.
- **function `names_budget`** [L786-788]: `def names_budget(selection)` - NAMES block budget: up to 8000 tokens, at most 1/20 of the role's usable context.
- **function `_keeper_reserve`** [L790-793]: `def _keeper_reserve(selection)` - Planning reserve for the keeper's notebook input (excerpt incl. story, and the name table); the
- **function `_names_text`** [L795-800]: `def _names_text(job, text, selection, budget=None)` - Binding NAMES block for ``text`` (every name when ``text`` is None); empty without a table.
- **function `_join_context`** [L802-803]: `def _join_context(*parts)`
- **function `bridge_chars`** [L805-807]: `def bridge_chars(selection)` - Per-side bridge size: 4000 chars, less for small-context models.
- **function `_filler`** [L809-816]: `def _filler(char, length)` - ``char * length`` with every 64th char replaced by whitespace of the same UTF-8
- **function `_synthetic_notebook_excerpt`** [L818-819]: `def _synthetic_notebook_excerpt(budget=BOOK_NOTEBOOK_TOKEN_BUDGET)`
- **function `_synthetic_book_context`** [L821-823]: `def _synthetic_book_context(budget=BOOK_NOTEBOOK_TOKEN_BUDGET, bridge=BRIDGE_CHARS, names=NAMES_TOKEN_BUDGET)`
- **function `_tail_at_boundary`** [L825-834]: `def _tail_at_boundary(text, limit=BRIDGE_CHARS)` - Last <= ``limit`` chars of ``text`` starting at a paragraph or sentence boundary when one exists.
- **function `_book_context`** [L836-850]: `def _book_context(job, groups, index, selection)` - Rendered translation context for chapter ``index``: notebook excerpt plus a bounded
- **function `_has_role`** [L852-857]: `def _has_role(configuration, role)`
- **function `_keeper_note`** [L859-861]: `def _keeper_note(job, text)`
- **function `_clear_keeper_notes`** [L863-869]: `def _clear_keeper_notes(job, index, partial=True)` - A successful keeper update of chapter ``index`` retires that chapter's earlier failure notes.
- **function `_merge_names`** [L871-878]: `def _merge_names(job, entries, chapter_index, origin)` - Add-only merge into the job's name table; identical Hebrew for different names is noted.
- **function `_run_keeper`** [L882-947]: `def _run_keeper(job, key, index, records, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, tail_usd, prefix=None)` - Update the book notebook from chapter ``index``. Never fails the job for the keeper:
- **function `_remaining_reserve`** [L951-954]: `def _remaining_reserve(job)` - Conservative ceiling of the chapters not completed yet (protected from table/window calls).
- **function `_source_prompt`** [L956-963]: `def _source_prompt(job, groups, first, last, selection, profile, language, ask_voice=False)` - Source-pass prompt for chapters ``first..last`` of the ORIGINAL book and the names so far;
- **function `_source_chunk`** [L965-980]: `def _source_chunk(job, groups, first, selection, profile, language, cap, ask_voice=False)` - Last chapter of the next chunk from ``first``: consecutive chapters within
- **function `_seed_user_terms`** [L982-998]: `def _seed_user_terms(job, structure)` - USER-TERMS: the personal-glossary terms of the job's snapshot that occur in the document
- **function `_run_name_table`** [L1000-1057]: `def _run_name_table(job, groups, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory)` - Build the book's name table before chapter 1 by reading the whole ORIGINAL book in chunks
- **function `_unit_notebook`** [L1059-1063]: `def _unit_notebook(job, record, selection)` - Unit-review context: the names in the unit, then the notebook entries matching it.
- **function `_window_records`** [L1065-1071]: `def _window_records(job, groups, start, end)`
- **function `_cross_reference`** [L1073-1076]: `def _cross_reference(window_start, low)` - The overlap chapter of a window/part: already checked with the chapters before it, so it
- **function `_cross_prompt`** [L1078-1086]: `def _cross_prompt(job, groups, start, end, selection, profile, reference=None)`
- **function `_cross_parts`** [L1088-1101]: `def _cross_parts(job, groups, start, end, selection, profile, cap)` - Contiguous parts of a window (at least two chapters, one chapter of overlap) whose prompt
- **function `_run_cross_windows`** [L1103-1128]: `def _run_cross_windows(job, groups, structure, glossary, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, save, format_repaired)` - Run every due cross-chapter QA window once, in order: chapters 1-8, 8-15, 15-22, ...
- **function `_cross_skip`** [L1130-1133]: `def _cross_skip(job, state, start, end, reason, save)`
- **function `_exception_once`** [L1135-1137]: `def _exception_once(job, exception)`
- **function `_run_cross_window`** [L1139-1248]: `def _run_cross_window(job, groups, structure, glossary, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, save, format_repaired, key, state, qa_selection, cap)` - One window; returns False when the window was skipped because of a failed call or budget
- **function `cross_review_available`** [L1250-1263]: `def cross_review_available(job)` - True when the cross-chapter review can be prepared for this job (see enable_cross_review).
- **function `enable_cross_review`** [L1265-1289]: `def enable_cross_review(job)` - Prepare the name table and the cross-chapter QA windows for an existing notebook job; the
- **function `plan_chapter`** [L1291-1441]: `def plan_chapter(structure, glossary, unit_ids, configuration, quality, profile_id, document_state=None, headroom_fraction=None, keeper=False)`
- **function `_passthrough_plan`** [L1443-1460]: `def _passthrough_plan(structure, glossary, configuration, quality, profile_id, keeper)` - Plan for a chapter group holding only passthrough units: no provider call.
- **function `estimate_preview`** [L1462-1465]: `def estimate_preview(*args, **kwargs)`
- **function `_balanced_cuts`** [L1471-1505]: `def _balanced_cuts(chars, preferred, parts, limit)` - Cut positions (indices where a new part starts) splitting ``chars`` into
- **function `_heading_boundaries`** [L1507-1514]: `def _heading_boundaries(structure, unit_ids)` - Indices of units whose first linked node is not a plain paragraph.
- **function `fit_chapter_groups`** [L1516-1565]: `def fit_chapter_groups(structure, glossary, groups, configuration, quality, profile_id)` - Split any chapter group that exceeds ``MAX_CHAPTER_SOURCE_CHARS`` or whose
- **function `unit_policy_for`** [L1571-1592]: `def unit_policy_for(configuration)` - ``None`` when the default unit size keeps a worst-case unit's output cap
- **function `units_fit_translator`** [L1594-1600]: `def units_fit_translator(structure, configuration)` - True when every actual unit's worst-case output stays within half the
- **function `repartition_qa_groups`** [L1602-1625]: `def repartition_qa_groups(unit_records, capabilities, headroom_fraction=None, *, selection=None)`
- **function `_split_until_fits`** [L1627-1636]: `def _split_until_fits(groups, fits)` - Halve only the groups that do not fit; the others (and their saved results) keep their place.
- **function `_qa_group_fits`** [L1638-1642]: `def _qa_group_fits(group, configuration, profile, selection, notebook, prefix)` - The group with everything its real call carries: notebook, names and source units.
- **function `detect_risk_triggers`** [L1644-1655]: `def detect_risk_triggers(record, profile=None)`
- **function `_correction_prompt`** [L1657-1665]: `def _correction_prompt(record, issues)`
- **function `_correction_issue_limit`** [L1667-1672]: `def _correction_issue_limit(record, selection, cap)`
- **function `_json_items`** [L1679-1701]: `def _json_items(raw_text)` - ``(value, repaired)``. Strict JSON first. Otherwise the answer is read as a
- **function `_item_stream`** [L1704-1720]: `def _item_stream(text, pos)`
- **function `_copies_source`** [L1723-1726]: `def _copies_source(source, translation)` - True when a target in the source's own script is the untranslated source (six or more words).
- **function `_untranslatable_passthrough`** [L1729-1731]: `def _untranslatable_passthrough(record)`
- **function `_unit_record`** [L1734-1755]: `def _unit_record(job, structure, unit, translated, state_version, passthrough=None, glossary=None)` - A job unit record. ``source_text`` shows note marks as [^n]; a passthrough unit
- **function `parse_batch_translation_response`** [L1758-1840]: `def parse_batch_translation_response(raw_text, expected_unit_ids, source_texts=None, on_format_repair=None, context_unit_ids=())` - Batch translation parse: rejects missing/duplicate/unknown/out-of-order
- **function `_state_candidates_from_chapter_qa`** [L1845-1866]: `def _state_candidates_from_chapter_qa(proposed_updates, *, document_id, chapter_node_id, unit_ids, source_chapter)` - Adapt review_qa's grounded ``proposed_state_updates`` into
- **class `ResolvedCall`** [L1872-1878] decorators: @dataclass(frozen=True)
- **function `_raw`** [L1880-1881]: `def _raw(result)`
- **function `_controlled`** [L1883-1971]: `def _controlled(job_id, role, stage, prompt, configuration, cap, store, journal, hard_list_usd, max_calls, shared_output_cap, validator, dependencies, adapter_factory=None, protect_tail_usd=0.0)`
- **function `dispatch_batch_translation`** [L1973-1985]: `def dispatch_batch_translation(job_id, structure, glossary, unit_ids, profile_id, configuration, store, journal, hard_list_usd, max_calls, call_output_cap, shared_output_cap, qa_tail_usd=0.0, document_state=None, adapter_factory=None, source_unit_ids=None, on_format_repair=None)`
- **function `_run_review`** [L1987-2006]: `def _run_review(job_id, role, records, configuration, profile, store, journal, hard_list_usd, max_calls, shared_output_cap, adapter_factory, prefix, tail, stage='pass', policy='all', book_notebook='')` - ``book_notebook``: the chapter excerpt for chapter QA, or the entries relevant to
- **function `_resolved_review_prompt`** [L2008-2020]: `def _resolved_review_prompt(request, role, records, prefix, unit_notebook='')`
- **function `_issue_unit`** [L2022-2029]: `def _issue_unit(issue, records)`
- **function `_job_chapter_groups`** [L2031-2045]: `def _job_chapter_groups(job, structure, glossary, units, configuration, quality, profile)` - Chapter groups for this job. Once planned, a job's grouping is fixed:
- **function `execute_document_chapters`** [L2047-2348]: `def execute_document_chapters(job, structure, glossary, units, configuration, store, folder, persist, adapter_factory=None)`

