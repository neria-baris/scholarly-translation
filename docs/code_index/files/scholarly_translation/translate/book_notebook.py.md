# `scholarly_translation/translate/book_notebook.py`

- Source: [scholarly_translation/translate/book_notebook.py](../../../../../scholarly_translation/translate/book_notebook.py)
- Kind: python
- Lines: 717

## Module docstring

> Rolling, model-maintained book notebook (``book-notebook@1``).

## Imports

### Internal (repo files)

- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 18, via relative)
- `from .name_table import _occurs, plain_form` -> [scholarly_translation/translate/name_table.py](name_table.py.md) (line 19, via relative)
- `from ..budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 546, via relative) (inside a function)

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

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 16, import)
- [scholarly_translation/translate/name_table.py](name_table.py.md) (line 349, import)
- [scholarly_translation/translate/name_table.py](name_table.py.md) (line 358, import)
- [scholarly_translation/translate/name_table.py](name_table.py.md) (line 389, import)
- [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 13, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1312, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 10, import)
- [tests/translate/test_book_notebook.py](../../tests/translate/test_book_notebook.py.md) (line 6, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 9, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 16, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 5, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 15, import)
- [tests/translate/test_term_correction.py](../../tests/translate/test_term_correction.py.md) (line 5, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 12, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 10, import)

## Top-level constants

- `KEY_WORD_TITLE`
- `MAX_EARLIER_RENDERINGS`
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
- `_FENCE_RE`
- `_PROFILE_GUIDANCE`
- `_PROMPT_PATH`
- `_TERM_TAGS`

## Classes and functions

- **class `NotebookError(ValueError)`** [L81-82]
- **function `_norm_text`** [L85-86]: `def _norm_text(value)`
- **function `_clip`** [L89-92]: `def _clip(value, limit)`
- **function `_norm_tags`** [L95-109]: `def _norm_tags(tags)`
- **function `_norm_terms`** [L112-124]: `def _norm_terms(terms)`
- **function `make_entry_id`** [L127-129]: `def make_entry_id(document_id, title, first_tag)`
- **function `new_notebook`** [L132-136]: `def new_notebook(document_id)`
- **function `validate_notebook`** [L139-181]: `def validate_notebook(nb)` - Return True, or raise NotebookError if ``nb`` is not a well-formed book-notebook@1.
- **function `build_keeper_prompt`** [L186-202]: `def build_keeper_prompt(notebook_excerpt_text, source_chapter, hebrew_chapter, chapter_index, profile_id, story_words=None, names_text='')`
- **function `_decode_with_repair`** [L211-228]: `def _decode_with_repair(text, start, keys)` - raw_decode at ``start``; delete a stray ] or } at the error position (<= 4 times).
- **function `extract_json_object`** [L231-255]: `def extract_json_object(raw_text, keys)` - Return ``(obj, repaired)`` for the JSON object in model output, or ``(None, False)``.
- **function `_report`** [L258-260]: `def _report(status, warnings=None)`
- **function `apply_keeper_response`** [L263-317]: `def apply_keeper_response(notebook, raw_text, chapter_index)` - Return ``(new_notebook, report)``; never mutates ``notebook``, never raises on model output.
- **function `add_voice_entries`** [L324-361]: `def add_voice_entries(notebook, voice, chapter_index=0)` - BOOK-VOICE: the register and key words decided before chapter 1 as ordinary global entries
- **function `add_user_terms`** [L368-409]: `def add_user_terms(notebook, terms, chapter_index=0)` - USER-TERMS: the user's personal-glossary terms (``user_glossary`` rows that occur in the
- **function `user_terms`** [L412-416]: `def user_terms(notebook)` - Active human user-term entries as ``[(forms, rendering)]``.
- **function `_shadowed_ids`** [L419-427]: `def _shadowed_ids(entries)` - Model entries that share a source form with a human entry: the human choice wins, so
- **function `_set_rendering`** [L433-444]: `def _set_rendering(entry, rendering, rep)` - A changed rendering never disappears silently: a term with one form keeps it (reported in
- **function `_protected`** [L447-448]: `def _protected(entry)`
- **function `_has_content`** [L451-452]: `def _has_content(op)`
- **function `_apply_op`** [L455-540]: `def _apply_op(nb, op, i, chapter, by_id, by_title, rep)`
- **function `_default_counter`** [L545-547]: `def _default_counter(text)`
- **function `_entry_line`** [L550-561]: `def _entry_line(e, with_id=False)`
- **function `_ranked_entries`** [L564-581]: `def _ranked_entries(notebook, text)` - Active entries as (pinned, matching, other global, recent local) buckets for ``text``.
- **function `_shorter`** [L587-589]: `def _shorter(text, what)`
- **function `render_for_chapter`** [L592-658]: `def render_for_chapter(notebook, chapter_source, token_budget=6000, count_tokens=None, story_share=STORY_SHARE, *, with_ids=False, keep_story=False)` - Deterministic, budgeted excerpt of the notebook for the chapter about to be handled.
- **function `render_entries_for_text`** [L661-676]: `def render_entries_for_text(notebook, text, token_budget=3000, count_tokens=None)` - Only the pinned entries and the entries whose match terms occur in ``text``
- **function `render_markdown`** [L681-717]: `def render_markdown(notebook)`

