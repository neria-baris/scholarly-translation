# `scholarly_translation/translate/name_table.py`

- Source: [scholarly_translation/translate/name_table.py](../../../../../scholarly_translation/translate/name_table.py)
- Kind: python
- Lines: 527

## Module docstring

> Book name table (``name-table@1``): one binding Hebrew form per name.

## Imports

### Internal (repo files)

- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 18, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 19, via relative)
- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 338, via relative) (inside a function)
- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 347, via relative) (inside a function)
- `from ..budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 441, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `copy` (lines 12)
- `functools` (lines 13)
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

- [scholarly_translation/review/cross_chapter_qa.py](../review/cross_chapter_qa.py.md) (line 8, import)
- [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 15, import)
- [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 19, import)
- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 20, import)
- [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 15, import)
- [scholarly_translation/translate/user_glossary.py](user_glossary.py.md) (line 20, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1210, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 14, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 19, import)
- [tests/translate/test_name_table.py](../../tests/translate/test_name_table.py.md) (line 6, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 8, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 18, import)
- [tests/translate/test_term_correction.py](../../tests/translate/test_term_correction.py.md) (line 7, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 14, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 10, import)

## Top-level constants

- `CASED_LANGUAGES`
- `GENDERS`
- `HEADER`
- `KINDS`
- `MAX_ALIAS`
- `MAX_ALIASES`
- `MAX_CANDIDATE`
- `MAX_ENTRIES`
- `MAX_HEBREW`
- `MAX_KEY_WORD`
- `MAX_KEY_WORDS`
- `MAX_KEY_WORD_FORMS`
- `MAX_NOTE`
- `MAX_REGISTER`
- `MAX_SOURCE`
- `MAX_WARNINGS`
- `MAX_WARNING_LEN`
- `ORIGINS`
- `SCHEMA`
- `STATUSES`
- `_CJK`
- `_CJK_RE`
- `_NIQQUD_RE`
- `_OPENERS`
- `_PLACEHOLDER_RE`
- `_PROFILE_GUIDANCE`
- `_PROMPT_PATH`
- `_SPACED_WORD_RE`
- `_VOICE_GUIDANCE`
- `_VOICE_TASK`
- `_WORD_RE`

## Classes and functions

- **class `NameTableError(ValueError)`** [L51-52]
- **function `_clip`** [L55-58]: `def _clip(value, limit)`
- **function `_nfc`** [L61-62]: `def _nfc(value)`
- **function `_key`** [L65-66]: `def _key(value)`
- **function `_has_hebrew`** [L69-71]: `def _has_hebrew(value)` - A letter of the active target language (Hebrew letters unless a pack is in use).
- **function `plain_form`** [L74-76]: `def plain_form(value)` - ``value`` without niqqud and cantillation marks (as Hebrew prose is written).
- **function `new_table`** [L79-80]: `def new_table()`
- **function `_check_entry`** [L83-107]: `def _check_entry(e, i)`
- **function `validate_table`** [L110-125]: `def validate_table(table)`
- **function `_is_sentence_initial`** [L130-134]: `def _is_sentence_initial(text, start)`
- **function `name_candidates`** [L137-192]: `def name_candidates(texts, language, limit=400, min_count=2, snippet_chars=0)` - Capitalized words/sequences for the name-table prompt; ``[]`` for uncased languages.
- **function `build_source_pass_prompt`** [L253-281]: `def build_source_pass_prompt(chapters, names_text, candidates, profile_id, source_language, ask_voice=False)` - Prompt for one source-pass step: consecutive ORIGINAL chapters ``[{"index","source"}]``.
- **function `_clean_entry`** [L286-318]: `def _clean_entry(item, origin)`
- **function `parse_names`** [L321-334]: `def parse_names(value, origin='prepass')` - ``value`` (model output) -> ``(entries, dropped)``; never raises.
- **function `parse_prepass_response`** [L337-342]: `def parse_prepass_response(raw)`
- **function `parse_voice`** [L345-377]: `def parse_voice(raw)` - The optional ``voice`` of a first source-pass answer -> cleaned dict or ``None``; never raises.
- **function `_add_warning`** [L382-385]: `def _add_warning(table, text)`
- **function `merge_names`** [L388-435]: `def merge_names(table, entries, chapter_index, origin)` - Add-only merge; returns ``(new_table, report)`` and never mutates the inputs.
- **function `_default_count`** [L440-442]: `def _default_count(text)`
- **function `_search_text`** [L446-448]: `def _search_text(text, ignore_case)` decorators: @functools.lru_cache(maxsize=8)
- **function `_occurs`** [L451-465]: `def _occurs(form, text, ignore_case=False)` - ``form`` in ``text`` as a whole word, however either writes its accents. CJK text has no
- **function `_line`** [L468-471]: `def _line(e, hebrew)`
- **function `_alike_key`** [L474-477]: `def _alike_key(hebrew)`
- **function `_shown_forms`** [L480-486]: `def _shown_forms(entries)` - Plain forms, except where two different stored forms would read alike without niqqud.
- **function `render_names`** [L489-510]: `def render_names(table, text=None, token_budget=None, count_tokens=None)`
- **function `_cell`** [L513-514]: `def _cell(value)`
- **function `render_markdown`** [L517-527]: `def render_markdown(table)` - The table as a Markdown section for the notebook download; "" when it has no entries.

