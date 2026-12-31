# `scholarly_translation/translate/chapter_pipeline.py`

- Source: [scholarly_translation/translate/chapter_pipeline.py](../../../../../scholarly_translation/translate/chapter_pipeline.py)
- Kind: python
- Lines: 3061

## Module docstring

> Chapter planning and bounded, journalled execution. All outputs are drafts.

## Imports

### Internal (repo files)

- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 17, via relative)
- `from . import context_strategy` -> [scholarly_translation/translate/context_strategy.py](context_strategy.py.md) (line 18, via relative)
- `from ..core import document_state` -> [scholarly_translation/core/document_state.py](../core/document_state.py.md) (line 19, via relative)
- `from ..review import review_qa` -> [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 20, via relative)
- `from ..core import article_layout, typography` -> [scholarly_translation/core/article_layout.py](../core/article_layout.py.md), [scholarly_translation/core/typography.py](../core/typography.py.md) (line 21, via relative)
- `from ..review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../review/cross_chapter_qa.py.md) (line 22, via relative)
- `from . import name_table` -> [scholarly_translation/translate/name_table.py](name_table.py.md) (line 23, via relative)
- `from . import user_glossary` -> [scholarly_translation/translate/user_glossary.py](user_glossary.py.md) (line 24, via relative)
- `from ..core.formal_checks import has_translatable_words, run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 25, via relative)
- `from ..review.output_checks import NOTE_ONLY_TYPES, length_error, lost_paragraphs, paragraphs, run_output_checks` -> [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 26, via relative)
- `from ..sources.epub_archive import MATH_CLOSE, MATH_OPEN` -> [scholarly_translation/sources/epub_archive.py](../sources/epub_archive.py.md) (line 27, via relative)
- `from ..review.semantic_review import detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 28, via relative)
- `from .glossary import validate_glossary` -> [scholarly_translation/translate/glossary.py](glossary.py.md) (line 29, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 30, via relative)
- `from ..models.adapter import CacheablePrompt, TextGenerationResult, build_translation_adapter, OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 31, via relative)
- `from ..models.config import ModelConfigError` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 32, via relative)
- `from .translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](translation.py.md) (line 33, via relative)
- `from ..budget.runtime_controls import ControlStore, PersistentBudget, RuntimeCache` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 34, via relative)
- `from ..core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 35, via relative)
- `from ..budget.token_counting import count_tokens, upper_bound_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 36, via relative)
- `from ..models.catalog import estimate_cost, CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 37, via relative)
- `from ..models.timing import PARALLEL_TIME_SHARE, TIMING_VERSION, planned_seconds` -> [scholarly_translation/models/timing.py](../models/timing.py.md) (line 38, via relative)
- `from ..budget.reasoning_budget import review_output_cap, review_reasoning_headroom, REVIEW_CAP_VERSION` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 39, via relative)
- `from .translation_profiles import style_profile_text, SUPPORTED_PROFILE_IDS, PROMPT_VERSIONS, CONFIG_VERSIONS` -> [scholarly_translation/translate/translation_profiles.py](translation_profiles.py.md) (line 40, via relative)
- `from ..core.work_journal import WorkJournal, step_identity` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 41, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 42, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 43, via relative)
- `from . import term_correction` -> [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 698, via relative) (inside a function)
- `from ..models.catalog import resolve` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 732, via relative) (inside a function)
- `from ..core.document_structure import DEFAULT_MAX_UNIT_WORDS` -> [scholarly_translation/core/document_structure.py](../core/document_structure.py.md) (line 1986, via relative) (inside a function)
- `from .document_draft import chapter_groups` -> [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 2664, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `collections` (lines 11)
- `concurrent` (lines 12)
- `contextlib` (lines 3)
- `contextvars` (lines 4)
- `dataclasses` (lines 13)
- `difflib` (lines 14)
- `functools` (lines 15)
- `hashlib` (lines 5)
- `json` (lines 6)
- `math` (lines 7)
- `pathlib` (lines 16)
- `re` (lines 8)
- `threading` (lines 9)
- `time` (lines 10)
- `types` (lines 2019, 2633)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 34, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 539, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 794, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 14, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 37, import)
- [scholarly_translation/translate/job_blocks.py](job_blocks.py.md) (line 14, import)
- [scholarly_translation/translate/job_blocks.py](job_blocks.py.md) (line 15, import)
- [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 14, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 226, import)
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
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 13, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 16, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 17, import)
- [tests/translate/test_meaning_review.py](../../tests/translate/test_meaning_review.py.md) (line 11, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 12, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 16, import)
- [tests/translate/test_parallel_calls.py](../../tests/translate/test_parallel_calls.py.md) (line 14, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 12, import)
- [tests/translate/test_planner_fillers.py](../../tests/translate/test_planner_fillers.py.md) (line 4, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 6, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 16, import)
- [tests/translate/test_term_correction.py](../../tests/translate/test_term_correction.py.md) (line 6, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 13, import)
- [tests/ui/test_automation_2_contract.py](../../tests/ui/test_automation_2_contract.py.md) (line 7, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 10, import)

## Top-level constants

- `BLANK_PARAGRAPH_NOTE`
- `BOOK_NOTEBOOK_TOKEN_BUDGET`
- `BRIDGE_CHARS`
- `CALLS_TOGETHER`
- `CHAPTERS_TOGETHER`
- `CROSS_QA_SKIPPED_NOTE`
- `DEFAULT_STORY_WORDS`
- `ENVELOPE_TOKENS`
- `HEADING_KINDS`
- `HEBREW_EXPANSION_HYPOTHESIS`
- `KEEPER_KEPT_NOTE`
- `KEEPER_MAX_OUTPUT_TOKENS`
- `KEEPER_PARTIAL_NOTE`
- `KEEPER_ROLES`
- `KEEPER_SKIPPED_NOTE`
- `KEEPER_SOURCE_REFERENCE`
- `KEEPER_TOO_LARGE_NOTE`
- `MAX_ANSWER_KEYS`
- `MAX_CHAPTER_SOURCE_CHARS`
- `MEANING_ROLE`
- `MEANING_TEXT`
- `MIN_UNIT_POLICY_WORDS`
- `MISSING_TEXT_NOTE`
- `NAMES_TOKEN_BUDGET`
- `NAME_CONFLICT_NOTE`
- `NAME_CORRECTED_NOTE`
- `NAME_SOURCE_CHUNK_TOKENS`
- `NAME_SUGGESTED_NOTE`
- `NAME_TABLE_OUTPUT_TOKENS`
- `NAME_TABLE_SKIPPED_NOTE`
- `NOTEBOOK_QA_STATE_RULE`
- `NOTE_MARK_RULE`
- `NOTE_UNIT_RULE`
- `OUTLINE_CHUNK_CHAPTERS`
- `OUTPUT_FOCUS_TYPES`
- `PARAGRAPHS_AGAIN_RULE`
- `PARAGRAPH_RULE`
- `PARALLEL_CALLS`
- `PLAN_MARGIN`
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
- `_DEFECT_PROBLEMS`
- `_HAS_PEERS`
- `_HEBREW_QUOTE_RE`
- `_HOLDS_TURN`
- `_ITEM_PUNCTUATION`
- `_KEEPER_STAGE`
- `_MATERIAL_SEVERITIES`
- `_MATH_TOKEN_RE`
- `_NAME_TABLE_STAGE`
- `_OMISSION_RE`
- `_OMIT_MARKER`
- `_PIECE_JOIN_SLACK`
- `_PREFIX_MID`
- `_QA_STATE_SECTION_RE`
- `_QA_TEMPLATE_RESERVE_TOKENS`
- `_SEVERITY_RANK`
- `_SPLIT_COUNT_CHARS`
- `_TOGETHER`
- `_TOKEN_CACHE`
- `_TOKEN_CACHE_CHARS`
- `_TOKEN_CACHE_LIMIT_CHARS`
- `_UNIT_SLACK_TOKENS`
- `_VALIDATED`

## Classes and functions

- **function `_package_code_fingerprint`** [L56-61]: `def _package_code_fingerprint()`
- **function `_material_findings`** [L68-71]: `def _material_findings(findings)`
- **function `_check_terms`** [L75-88]: `def _check_terms(structure, glossary, unit_id)` - Approved glossary terms of one unit for the deterministic checks ([] when unavailable).
- **function `_unit_findings`** [L90-107]: `def _unit_findings(source, target, language, job=None, structure=None, glossary=None, unit_id=None)` - Formal findings for a unit, each proper-name candidate kept once per token, then the
- **function `_clean`** [L109-111]: `def _clean(job, record_source, text)` - The mechanical clean-up of new books; a book begun before it keeps one style.
- **function `_defect_issues`** [L116-121]: `def _defect_issues(record)` - Typing defects found without a model, phrased like review issues.
- **function `_corrects_automatically`** [L123-127]: `def _corrects_automatically(issue)` - Unit-review issues have no category; chapter-QA issues do. The cross-chapter QA rule,
- **function `_applies_automatically`** [L129-132]: `def _applies_automatically(issue)` - Unit-review and chapter-QA issues the chapter correction sends to the translator.
- **function `_issue_key`** [L134-135]: `def _issue_key(issue)`
- **function `_text_at_review`** [L137-140]: `def _text_at_review(record)` - The text unit reviews and chapter QA saw: they run before any correction but the user's own.
- **function `_issue_still_present`** [L142-147]: `def _issue_still_present(issue, record)` - False once a later correction or edit rewrote the span the issue cites.
- **function `_correction_version`** [L151-154]: `def _correction_version(record, reason, issues)` - The text a correction replaces, with the gravest issue that correction was asked to fix.
- **function `_keep_quotes`** [L156-183]: `def _keep_quotes(before, after)` - ``after`` with the quotation marks put back that a model's correction of ``before`` left out beside
- **function `_keep_words`** [L185-206]: `def _keep_words(before, after, issues)` - A model's correction ``after`` of ``before``, with the words put back that it left out although no
- **function `_undo_worse_correction`** [L208-222]: `def _undo_worse_correction(job, record, recheck, structure, glossary)` - Bring back the text before the last correction when the recheck finds, in words that
- **function `set_corrected_term`** [L224-231]: `def set_corrected_term(job, record, text)` - Replace a unit's text after the user corrected a name or term; the earlier text is kept.
- **function `_run_term_corrections`** [L233-258]: `def _run_term_corrections(job, structure, configuration, store, journal, hard, max_calls, shared_cap, adapter_factory, save, format_repaired)` - Send the units of the terms the user corrected (term_correction.apply_correction), one bounded
- **function `_omissions`** [L262-268]: `def _omissions(record)` - What only the recheck reported as left out. It is corrected once more; other issues it reports stay notes.
- **function `_sent_issue_keys`** [L270-276]: `def _sent_issue_keys(record, located)`
- **function `_chapter_issue_plan`** [L278-316]: `def _chapter_issue_plan(job, key, records, chapter)` - Pure. ``({unit_id: (issues to send, keys already sent)}, exceptions)`` for one chapter's
- **function `review_suggestions`** [L318-334]: `def review_suggestions(job)` - ``{chapter index: unit count}``: finished chapters whose stored reviews hold suggestions
- **function `enable_review_suggestions`** [L338-351]: `def enable_review_suggestions(job)` - Reopen the finished chapters with unsent review suggestions; the normal resume corrects
- **class `ChapterPipelineError(ValueError)`** [L353-354]
- **class `PipelinePaused(ChapterPipelineError)`** [L356-357]
- **class `_NoRoomTogether(Exception)`** [L359-360] - No budget left beside the other chapters in work; the chapter may still fit alone.
- **function `_require`** [L362-364]: `def _require(condition, message)`
- **function `estimate_output_token_cap`** [L366-367]: `def estimate_output_token_cap(source_chars)`
- **function `_units_by_id`** [L369-370]: `def _units_by_id(structure)`
- **function `_tok`** [L384-394]: `def _tok(text, model=None)`
- **function `_ub`** [L397-411]: `def _ub(text, model=None)` - ``_tok(text, model)['upper_bound']`` without encoding text whose bound is the byte bound.
- **function `_count_prompt`** [L414-422]: `def _count_prompt(prompt, model=None)` - Same contract as ``count_tokens`` (``upper_bound`` never below the exact
- **function `_prompt_ub`** [L425-429]: `def _prompt_ub(prompt, model=None)` - ``_count_prompt(prompt, model)['upper_bound']``, counted the same way through ``_ub``.
- **class `_TermResolver`** [L432-495] - Per-plan terminology resolution with the semantics of
- **method `_TermResolver.__init__`** [L437-456]: `def __init__(self, structure, glossary, structure_fingerprint=None, glossary_fingerprint=None)`
- **method `_TermResolver.unit`** [L458-460]: `def unit(self, uid)`
- **method `_TermResolver.line`** [L462-467]: `def line(self, uid)`
- **method `_TermResolver.terms`** [L469-495]: `def terms(self, uid)` - Effective approved rules for one unit as ``[(rule_id, term_dict)]``.
- **function `_prefix_head`** [L500-502]: `def _prefix_head(language, profile)`
- **function `_prefix`** [L504-513]: `def _prefix(structure, glossary, ids, profile, _resolver=None)`
- **function `_batch_suffix`** [L515-528]: `def _batch_suffix(unit_ids, document_state, form=False)`
- **function `build_batch_translation_prompt`** [L546-568]: `def build_batch_translation_prompt(structure, glossary, unit_ids, profile_id, document_state=None, source_unit_ids=None, _resolver=None, _prefix_text=None, paragraphs=None, again=False)` - ``paragraphs`` (see ``_paragraphs_of``) asks for the units paragraph by paragraph.
- **function `_envelope_tokens`** [L570-571]: `def _envelope_tokens(unit_id)`
- **function `_translation_cap`** [L573-575]: `def _translation_cap(units)`
- **function `_paragraphs_cap`** [L579-580]: `def _paragraphs_cap(parts)`
- **function `_review_cap`** [L582-584]: `def _review_cap(selection, count=1)`
- **function `_unit_review_cap`** [L586-588]: `def _unit_review_cap(selection, record)`
- **function `_short_unit`** [L592-597]: `def _short_unit(record)` - Headings and labels (at most three words; a Japanese character counts as a word):
- **function `_fits`** [L604-608]: `def _fits(prompt, selection, cap)`
- **function `_meaning_review`** [L627-628]: `def _meaning_review(configuration)`
- **function `_meaning_quote`** [L630-640]: `def _meaning_quote(selection, definition, prompt, cap, record, first)` - ``_quote`` whose expected cost is that of a meaning review: about 2,900 tokens of answer for 11,000
- **function `_apply_anchored`** [L642-687]: `def _apply_anchored(job, record, issues, sent, structure, glossary)` - Replace each span of the meaning review in place, without a model, where it stands exactly once, as
- **function `_correct_names`** [L693-724]: `def _correct_names(job)` - At the end of the book: a form that the meaning reviews of two units asked for (or of the only
- **function `_resolve_required_roles`** [L726-741]: `def _resolve_required_roles(configuration, quality)`
- **function `_dummy_target`** [L743-746]: `def _dummy_target()` - One target-script letter for planner placeholders (Hebrew: alef).
- **function `_synthetic_target`** [L748-753]: `def _synthetic_target(source)`
- **function `_review_request`** [L755-766]: `def _review_request(role, records, configuration, profile, cap, policy='all', book_notebook='')`
- **function `_render_review`** [L768-784]: `def _render_review(request, role, unit_notebook='')`
- **function `_review_focus`** [L815-820]: `def _review_focus(flag_types)`
- **function `_review_transport`** [L822-826]: `def _review_transport(prompt, request, role, prefix, ids)`
- **function `_quote`** [L828-843]: `def _quote(selection, definition, prompt, cap)`
- **function `_pack_fast`** [L845-897]: `def _pack_fast(items, weights, verdict, exact_fits, message='one semantic unit cannot fit this role including prompt and output')` - Greedy contiguous packing with the same decisions as exact repacking.
- **function `_verdict_for`** [L900-911]: `def _verdict_for(selection, base_tokens, base_bytes, cap_of)`
- **function `_translation_cap_of`** [L913-914]: `def _translation_cap_of(size, sums)`
- **function `_terms_piece`** [L916-918]: `def _terms_piece(resolver, uid)`
- **function `_translation_weights`** [L920-933]: `def _translation_weights(units, model, resolver, full)`
- **function `_translation_base`** [L935-943]: `def _translation_base(selection, units, resolver, profile_id, document_state, full, full_prefix)`
- **function `_full_reading_fits`** [L945-961]: `def _full_reading_fits(units, translator, resolver, full_prefix, document_state, translation_prompt)` - ``all(_fits(prompt([u])) for u in units)`` without rendering and counting
- **function `_pack_translation`** [L963-968]: `def _pack_translation(units, translator, resolver, profile_id, document_state, full, full_prefix, translation_prompt)`
- **function `_pack_qa`** [L970-1003]: `def _pack_qa(records, qa_selection, configuration, profile_id, resolver, full_prefix, qa_prompt, book_notebook='')`
- **function `is_notebook_job`** [L1032-1034]: `def is_notebook_job(job)` - Single predicate: jobs planned with a book notebook; legacy jobs keep document_state.
- **function `resolve_keeper_role`** [L1036-1043]: `def resolve_keeper_role(configuration)`
- **function `_reasoning_room`** [L1045-1048]: `def _reasoning_room(selection)` - Reasoning tokens count as output: extra room for the notebook and name-table answers of a
- **function `keeper_output_cap`** [L1050-1055]: `def keeper_output_cap(selection, override=None)` - Keeper output bound; ``override`` is a user decision (job setting) that may
- **function `_middle_trim`** [L1057-1062]: `def _middle_trim(text, limit)`
- **function `_bounded_keeper_prompt`** [L1064-1076]: `def _bounded_keeper_prompt(source, hebrew, excerpt, chapter_index, profile_id, selection, cap, story_words=DEFAULT_STORY_WORDS, names_text='')` - Keeper prompt that fits the keeper role; the middle of the chapter source and
- **function `notebook_budget`** [L1078-1080]: `def notebook_budget(selection)` - Notebook excerpt budget: up to 60000 tokens, at most 1/10 of the role's usable context.
- **function `names_budget`** [L1082-1084]: `def names_budget(selection)` - NAMES block budget: up to 8000 tokens, at most 1/20 of the role's usable context.
- **function `_keeper_reserve`** [L1086-1089]: `def _keeper_reserve(selection)` - Planning reserve for the keeper's notebook input (excerpt incl. story, and the name table); the
- **function `_names_text`** [L1091-1096]: `def _names_text(job, text, selection, budget=None)` - Binding NAMES block for ``text`` (every name when ``text`` is None); empty without a table.
- **function `_missing_outlines`** [L1098-1105]: `def _missing_outlines(job, index)` - OVERLAP-1: the source pass's outline of each earlier chapter whose notebook update has not
- **function `_join_context`** [L1107-1108]: `def _join_context(*parts)`
- **function `bridge_chars`** [L1110-1112]: `def bridge_chars(selection)` - Per-side bridge size: 4000 chars, less for small-context models.
- **function `_filler`** [L1114-1121]: `def _filler(char, length)` - ``char * length`` with every 64th char replaced by whitespace of the same UTF-8
- **function `_synthetic_notebook_excerpt`** [L1123-1124]: `def _synthetic_notebook_excerpt(budget=BOOK_NOTEBOOK_TOKEN_BUDGET)`
- **function `_synthetic_book_context`** [L1126-1128]: `def _synthetic_book_context(budget=BOOK_NOTEBOOK_TOKEN_BUDGET, bridge=BRIDGE_CHARS, names=NAMES_TOKEN_BUDGET)`
- **function `_tail_at_boundary`** [L1130-1139]: `def _tail_at_boundary(text, limit=BRIDGE_CHARS)` - Last <= ``limit`` chars of ``text`` starting at a paragraph or sentence boundary when one exists.
- **function `_book_context`** [L1141-1156]: `def _book_context(job, groups, index, selection)` - Rendered translation context for chapter ``index``: notebook excerpt plus a bounded
- **function `_later_batch_context`** [L1158-1169]: `def _later_batch_context(context, records, selection)` - The context of a chapter's later batch: the end of the chapter's own translation so far takes
- **function `_has_role`** [L1171-1176]: `def _has_role(configuration, role)`
- **function `_keeper_note`** [L1178-1180]: `def _keeper_note(job, text)`
- **function `_note_missing_text`** [L1182-1188]: `def _note_missing_text(job)` - Compare every long unit with its source once more, on the texts as they are now.
- **function `_clear_keeper_notes`** [L1190-1196]: `def _clear_keeper_notes(job, index, partial=True)` - A successful keeper update of chapter ``index`` retires that chapter's earlier failure notes.
- **function `_merge_names`** [L1198-1206]: `def _merge_names(job, entries, chapter_index, origin)` - Add-only merge into the job's name table; identical Hebrew for different names is noted.
- **function `_run_keeper`** [L1210-1278]: `def _run_keeper(job, key, index, records, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, tail_usd, prefix=None, last=False)` - Update the book notebook from chapter ``index``. Never fails the job for the keeper:
- **function `_qa_notebook`** [L1280-1286]: `def _qa_notebook(job, records, selection, index)` - The names and notebook the chapter's QA follows: the decisions of the chapters before it, not
- **function `planned_cost`** [L1295-1296]: `def planned_cost(plan)`
- **function `needed_budget`** [L1298-1304]: `def needed_budget(plans)` - What a job must have to start: its planned cost, and room for its dearest single call at its worst.
- **function `_remaining_reserve`** [L1306-1310]: `def _remaining_reserve(job)` - Expected cost of the chapters not completed yet (protected from table/window calls, which may
- **function `_overlaps`** [L1312-1313]: `def _overlaps(job)`
- **function `_source_prompt`** [L1315-1322]: `def _source_prompt(job, groups, first, last, selection, profile, language, ask_voice=False)` - Source-pass prompt for chapters ``first..last`` of the ORIGINAL book and the names so far;
- **function `_source_chunk`** [L1324-1340]: `def _source_chunk(job, groups, first, selection, profile, language, cap, ask_voice=False)` - Last chapter of the next chunk from ``first``: consecutive chapters within
- **function `_seed_user_terms`** [L1342-1359]: `def _seed_user_terms(job, structure)` - USER-TERMS: the personal-glossary terms of the job's snapshot that occur in the document
- **function `_run_name_table`** [L1361-1425]: `def _run_name_table(job, groups, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory)` - Build the book's name table before chapter 1 by reading the whole ORIGINAL book in chunks
- **function `_unit_notebook`** [L1427-1431]: `def _unit_notebook(job, record, selection)` - Unit-review context: the names in the unit, then the notebook entries matching it.
- **function `_window_records`** [L1433-1439]: `def _window_records(job, groups, start, end)`
- **function `_cross_reference`** [L1441-1444]: `def _cross_reference(window_start, low)` - The overlap chapter of a window/part: already checked with the chapters before it, so it
- **function `_cross_prompt`** [L1446-1454]: `def _cross_prompt(job, groups, start, end, selection, profile, reference=None)`
- **function `_cross_parts`** [L1456-1469]: `def _cross_parts(job, groups, start, end, selection, profile, cap)` - Contiguous parts of a window (at least two chapters, one chapter of overlap) whose prompt
- **function `_run_cross_windows`** [L1471-1496]: `def _run_cross_windows(job, groups, structure, glossary, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, save, format_repaired)` - Run every due cross-chapter QA window once, in order: chapters 1-8, 8-15, 15-22, ...
- **function `_cross_skip`** [L1498-1501]: `def _cross_skip(job, state, start, end, reason, save)`
- **function `_exception_once`** [L1503-1505]: `def _exception_once(job, exception)`
- **function `_run_cross_window`** [L1507-1636]: `def _run_cross_window(job, groups, structure, glossary, configuration, profile, store, journal, hard, max_calls, shared_cap, adapter_factory, save, format_repaired, key, state, qa_selection, cap)` - One window; returns False when the window was skipped because of a failed call or budget
- **function `cross_review_available`** [L1638-1651]: `def cross_review_available(job)` - True when the cross-chapter review can be prepared for this job (see enable_cross_review).
- **function `enable_cross_review`** [L1653-1677]: `def enable_cross_review(job)` - Prepare the name table and the cross-chapter QA windows for an existing notebook job; the
- **function `plan_chapter`** [L1679-1847]: `def plan_chapter(structure, glossary, unit_ids, configuration, quality, profile_id, document_state=None, keeper=False, by_paragraphs=False)`
- **function `_passthrough_plan`** [L1849-1866]: `def _passthrough_plan(structure, glossary, configuration, quality, profile_id, keeper)` - Plan for a chapter group holding only passthrough units: no provider call.
- **function `estimate_preview`** [L1868-1872]: `def estimate_preview(*args, **kwargs)`
- **function `_balanced_cuts`** [L1878-1912]: `def _balanced_cuts(chars, preferred, parts, limit)` - Cut positions (indices where a new part starts) splitting ``chars`` into
- **function `_heading_boundaries`** [L1916-1923]: `def _heading_boundaries(structure, unit_ids)` - Indices of units that start with a heading (never a note, a quotation or a list).
- **function `fit_chapter_groups`** [L1925-1974]: `def fit_chapter_groups(structure, glossary, groups, configuration, quality, profile_id)` - Split any chapter group that exceeds ``MAX_CHAPTER_SOURCE_CHARS`` or whose
- **function `unit_policy_for`** [L1980-2001]: `def unit_policy_for(configuration)` - ``None`` when the default unit size keeps a worst-case unit's output cap
- **function `units_fit_translator`** [L2003-2009]: `def units_fit_translator(structure, configuration)` - True when every actual unit's worst-case output stays within half the
- **function `repartition_qa_groups`** [L2011-2034]: `def repartition_qa_groups(unit_records, capabilities, *, selection=None)`
- **function `_split_until_fits`** [L2036-2045]: `def _split_until_fits(groups, fits)` - Halve only the groups that do not fit; the others (and their saved results) keep their place.
- **function `_qa_group_fits`** [L2047-2051]: `def _qa_group_fits(group, configuration, profile, selection, notebook, prefix)` - The group with everything its real call carries: notebook, names and source units.
- **function `detect_risk_triggers`** [L2053-2064]: `def detect_risk_triggers(record, profile=None)`
- **function `_correction_prompt`** [L2066-2078]: `def _correction_prompt(record, issues)`
- **function `_correction_issue_limit`** [L2080-2085]: `def _correction_issue_limit(record, selection, cap)`
- **function `_json_items`** [L2093-2121]: `def _json_items(raw_text)` - ``(value, repaired)``. Strict JSON first. Otherwise the answer is read as a
- **function `_item_stream`** [L2124-2140]: `def _item_stream(text, pos)`
- **function `_copies_source`** [L2143-2146]: `def _copies_source(source, translation)` - True when a target in the source's own script is the untranslated source (six or more words).
- **function `_untranslatable_passthrough`** [L2149-2151]: `def _untranslatable_passthrough(record)`
- **function `_unit_record`** [L2154-2175]: `def _unit_record(job, structure, unit, translated, state_version, passthrough=None, glossary=None)` - A job unit record. ``source_text`` shows note marks as [^n]; a passthrough unit
- **function `parse_batch_translation_response`** [L2178-2262]: `def parse_batch_translation_response(raw_text, expected_unit_ids, source_texts=None, on_format_repair=None, context_unit_ids=())` - Batch translation parse: rejects missing/duplicate/unknown/out-of-order
- **function `_state_candidates_from_chapter_qa`** [L2267-2288]: `def _state_candidates_from_chapter_qa(proposed_updates, *, document_id, chapter_node_id, unit_ids, source_chapter)` - Adapt review_qa's grounded ``proposed_state_updates`` into
- **class `ResolvedCall`** [L2294-2300] decorators: @dataclass(frozen=True)
- **function `_raw`** [L2302-2304]: `def _raw(result)`
- **class `_Together`** [L2313-2319] - Chapters in work together. Only the thread that holds the turn touches the job; it gives the
- **method `_Together.__init__`** [L2316-2319]: `def __init__(self)`
- **function `_reach`** [L2321-2325]: `def _reach(step)`
- **function `_wait_for`** [L2327-2332]: `def _wait_for(step)`
- **function `_aside`** [L2335-2345]: `def _aside()` decorators: @contextlib.contextmanager - Let the other chapters go on while this thread waits.
- **function `_call_slot`** [L2348-2361]: `def _call_slot(job_id, journal)` decorators: @contextlib.contextmanager
- **function `_uncertain`** [L2363-2365]: `def _uncertain()` - Journal states of a call whose outcome is not known; beside peers an open call is only running.
- **function `_run_together`** [L2367-2390]: `def _run_together(job_id, chapters, run, store, journal)` - ``run(index, previous, store, journal)`` for every chapter, CHAPTERS_TOGETHER at a time.
- **function `_parallel`** [L2392-2439]: `def _parallel(job_id, tasks, store, journal, first_alone=False)` - Run ``[(function(store, journal), apply(result))]``: calls that do not read each other's
- **function `_controlled`** [L2441-2533]: `def _controlled(job_id, role, stage, prompt, configuration, cap, store, journal, hard_list_usd, max_calls, shared_output_cap, validator, dependencies, adapter_factory=None, protect_tail_usd=0.0)`
- **function `_paragraphs_of`** [L2535-2537]: `def _paragraphs_of(texts)` - {"2.5": the text of paragraph 5 of the second unit}, for the texts of units in order.
- **function `_asked_by_paragraphs`** [L2539-2547]: `def _asked_by_paragraphs(structure, units)` - The paragraphs of a first request, or None where it stays by units: outside EPUB, where no unit has
- **function `_units_of_paragraphs`** [L2551-2572]: `def _units_of_paragraphs(raw_text, keys, unit_ids)` - The answer to a request by paragraphs as an answer by units, or an error where a key is unknown,
- **function `dispatch_batch_translation`** [L2574-2605]: `def dispatch_batch_translation(job_id, structure, glossary, unit_ids, profile_id, configuration, store, journal, hard_list_usd, max_calls, call_output_cap, shared_output_cap, qa_tail_usd=0.0, document_state=None, adapter_factory=None, source_unit_ids=None, on_format_repair=None, by_paragraphs=False)`
- **function `_run_review`** [L2607-2626]: `def _run_review(job_id, role, records, configuration, profile, store, journal, hard_list_usd, max_calls, shared_output_cap, adapter_factory, prefix, tail, stage='pass', policy='all', book_notebook='')` - ``book_notebook``: the chapter excerpt for chapter QA, or the entries relevant to
- **function `_resolved_review_prompt`** [L2628-2640]: `def _resolved_review_prompt(request, role, records, prefix, unit_notebook='')`
- **function `_issue_unit`** [L2642-2649]: `def _issue_unit(issue, records)`
- **function `_job_chapter_groups`** [L2651-2665]: `def _job_chapter_groups(job, structure, glossary, units, configuration, quality, profile)` - Chapter groups for this job. Once planned, a job's grouping is fixed:
- **function `execute_document_chapters`** [L2667-3061]: `def execute_document_chapters(job, structure, glossary, units, configuration, store, folder, persist, adapter_factory=None)`

