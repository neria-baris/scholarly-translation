# `scholarly_translation/translate/book_notebook.py`

- Source: [scholarly_translation/translate/book_notebook.py](../../../../../scholarly_translation/translate/book_notebook.py)
- Kind: python
- Lines: 698

## Module docstring

> Rolling, model-maintained book notebook (``book-notebook@1``).

## Imports

### Internal (repo files)

- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 18, via relative)
- `from ..budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 523, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 9)
- `copy` (lines 11)
- `hashlib` (lines 12)
- `json` (lines 13)
- `pathlib` (lines 16)
- `re` (lines 14)
- `unicodedata` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 11, import)
- [scholarly_translation/translate/name_table.py](name_table.py.md) (line 341, import)
- [scholarly_translation/translate/name_table.py](name_table.py.md) (line 350, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1337, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 10, import)
- [tests/translate/test_book_notebook.py](../../tests/translate/test_book_notebook.py.md) (line 6, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 9, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 16, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 5, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 15, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 12, import)

## Top-level constants

- `KEY_WORD_TITLE`
- `MAX_ENTRIES`
- `MAX_HISTORY`
- `MAX_JSON_REPAIRS`
- `MAX_MATCH_TERMS`
- `MAX_MATCH_TERM_LEN`
- `MAX_NOTE`
- `MAX_RENDERING`
- `MAX_STORY`
- `MAX_SUMMARY`
- `MAX_TAGS`
- `MAX_TAG_LEN`
- `MAX_TITLE`
- `ORIGINS`
- `SCHEMA`
- `SCHOLARLY_SUGGESTED_TAGS`
- `SCOPES`
- `STATUSES`
- `STORY_SHARE`
- `SUGGESTED_TAGS`
- `USER_TERM_TAG`
- `USER_TERM_TITLE`
- `VOICE_TITLE`
- `_CJK_RE`
- `_FENCE_RE`
- `_PROFILE_GUIDANCE`
- `_PROMPT_PATH`

## Classes and functions

- **class `NotebookError(ValueError)`** [L80-81]
- **function `_norm_text`** [L84-85]: `def _norm_text(value)`
- **function `_clip`** [L88-91]: `def _clip(value, limit)`
- **function `_norm_tags`** [L94-108]: `def _norm_tags(tags)`
- **function `_norm_terms`** [L111-123]: `def _norm_terms(terms)`
- **function `make_entry_id`** [L126-128]: `def make_entry_id(document_id, title, first_tag)`
- **function `new_notebook`** [L131-135]: `def new_notebook(document_id)`
- **function `validate_notebook`** [L138-180]: `def validate_notebook(nb)` - Return True, or raise NotebookError if ``nb`` is not a well-formed book-notebook@1.
- **function `build_keeper_prompt`** [L185-201]: `def build_keeper_prompt(notebook_excerpt_text, source_chapter, hebrew_chapter, chapter_index, profile_id, story_words=None, names_text='')`
- **function `_decode_with_repair`** [L210-227]: `def _decode_with_repair(text, start, keys)` - raw_decode at ``start``; delete a stray ] or } at the error position (<= 4 times).
- **function `extract_json_object`** [L230-254]: `def extract_json_object(raw_text, keys)` - Return ``(obj, repaired)`` for the JSON object in model output, or ``(None, False)``.
- **function `_report`** [L257-259]: `def _report(status, warnings=None)`
- **function `apply_keeper_response`** [L262-316]: `def apply_keeper_response(notebook, raw_text, chapter_index)` - Return ``(new_notebook, report)``; never mutates ``notebook``, never raises on model output.
- **function `add_voice_entries`** [L323-360]: `def add_voice_entries(notebook, voice, chapter_index=0)` - BOOK-VOICE: the register and key words decided before chapter 1 as ordinary global entries
- **function `add_user_terms`** [L367-403]: `def add_user_terms(notebook, terms, chapter_index=0)` - USER-TERMS: the user's personal-glossary terms (``user_glossary`` rows that occur in the
- **function `user_terms`** [L406-410]: `def user_terms(notebook)` - Active human user-term entries as ``[(forms, rendering)]``.
- **function `_shadowed_ids`** [L413-421]: `def _shadowed_ids(entries)` - Model entries that share a source form with a human entry: the human choice wins, so
- **function `_protected`** [L424-425]: `def _protected(entry)`
- **function `_has_content`** [L428-429]: `def _has_content(op)`
- **function `_apply_op`** [L432-517]: `def _apply_op(nb, op, i, chapter, by_id, by_title, rep)`
- **function `_default_counter`** [L522-524]: `def _default_counter(text)`
- **function `_compile_terms`** [L527-540]: `def _compile_terms(entries)` - Per-entry matcher: one regex for spaced terms plus CJK substring list.
- **function `_entry_line`** [L543-552]: `def _entry_line(e, with_id=False)`
- **function `_ranked_entries`** [L555-574]: `def _ranked_entries(notebook, text)` - Active entries as (pinned, matching, other global, recent local) buckets for ``text``.
- **function `render_for_chapter`** [L580-639]: `def render_for_chapter(notebook, chapter_source, token_budget=6000, count_tokens=None, story_share=STORY_SHARE, *, with_ids=False, keep_story=False)` - Deterministic, budgeted excerpt of the notebook for the chapter about to be handled.
- **function `render_entries_for_text`** [L642-657]: `def render_entries_for_text(notebook, text, token_budget=3000, count_tokens=None)` - Only the pinned entries and the entries whose match terms occur in ``text``
- **function `render_markdown`** [L662-698]: `def render_markdown(notebook)`

