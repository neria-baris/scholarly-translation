# `scholarly_translation/translate/name_table.py`

- Source: [scholarly_translation/translate/name_table.py](../../../../../scholarly_translation/translate/name_table.py)
- Kind: python
- Lines: 517

## Module docstring

> Book name table (``name-table@1``): one binding Hebrew form per name.

## Imports

### Internal (repo files)

- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 17, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 18, via relative)
- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 341, via relative) (inside a function)
- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 350, via relative) (inside a function)
- `from ..budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../budget/token_counting.py.md) (line 444, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `copy` (lines 12)
- `pathlib` (lines 15)
- `re` (lines 13)
- `unicodedata` (lines 14)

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
- [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 16, import)
- [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 19, import)
- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 20, import)
- [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 15, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1345, import)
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
- `_HEBREW_RE`
- `_NIQQUD_RE`
- `_OPENERS`
- `_PLACEHOLDER_RE`
- `_PROFILE_GUIDANCE`
- `_PROMPT_PATH`
- `_SPACED_WORD`
- `_VOICE_GUIDANCE`
- `_VOICE_TASK`
- `_WORD_RE`

## Classes and functions

- **class `NameTableError(ValueError)`** [L50-51]
- **function `_clip`** [L54-57]: `def _clip(value, limit)`
- **function `_nfc`** [L60-61]: `def _nfc(value)`
- **function `_key`** [L64-65]: `def _key(value)`
- **function `_has_hebrew`** [L68-70]: `def _has_hebrew(value)` - A letter of the active target language (Hebrew letters unless a pack is in use).
- **function `plain_form`** [L73-75]: `def plain_form(value)` - ``value`` without niqqud and cantillation marks (as Hebrew prose is written).
- **function `new_table`** [L78-79]: `def new_table()`
- **function `_check_entry`** [L82-106]: `def _check_entry(e, i)`
- **function `validate_table`** [L109-124]: `def validate_table(table)`
- **function `_is_sentence_initial`** [L129-133]: `def _is_sentence_initial(text, start)`
- **function `name_candidates`** [L136-195]: `def name_candidates(texts, language, limit=400, min_count=2, snippet_chars=160)` - Capitalized words/sequences for the name-table prompt; ``[]`` for uncased languages.
- **function `build_source_pass_prompt`** [L256-284]: `def build_source_pass_prompt(chapters, names_text, candidates, profile_id, source_language, ask_voice=False)` - Prompt for one source-pass step: consecutive ORIGINAL chapters ``[{"index","source"}]``.
- **function `_clean_entry`** [L289-321]: `def _clean_entry(item, origin)`
- **function `parse_names`** [L324-337]: `def parse_names(value, origin='prepass')` - ``value`` (model output) -> ``(entries, dropped)``; never raises.
- **function `parse_prepass_response`** [L340-345]: `def parse_prepass_response(raw)`
- **function `parse_voice`** [L348-380]: `def parse_voice(raw)` - The optional ``voice`` of a first source-pass answer -> cleaned dict or ``None``; never raises.
- **function `_add_warning`** [L385-388]: `def _add_warning(table, text)`
- **function `merge_names`** [L391-438]: `def merge_names(table, entries, chapter_index, origin)` - Add-only merge; returns ``(new_table, report)`` and never mutates the inputs.
- **function `_default_count`** [L443-445]: `def _default_count(text)`
- **function `_occurs`** [L448-455]: `def _occurs(form, text)` - ``form`` in ``text`` as a whole word. CJK text has no spaces (ゲーデルの, 形式主義を), so a
- **function `_line`** [L458-461]: `def _line(e, hebrew)`
- **function `_alike_key`** [L464-467]: `def _alike_key(hebrew)`
- **function `_shown_forms`** [L470-476]: `def _shown_forms(entries)` - Plain forms, except where two different stored forms would read alike without niqqud.
- **function `render_names`** [L479-500]: `def render_names(table, text=None, token_budget=None, count_tokens=None)`
- **function `_cell`** [L503-504]: `def _cell(value)`
- **function `render_markdown`** [L507-517]: `def render_markdown(table)` - The table as a Markdown section for the notebook download; "" when it has no entries.

