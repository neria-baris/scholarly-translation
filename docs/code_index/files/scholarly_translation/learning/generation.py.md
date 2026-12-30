# `scholarly_translation/learning/generation.py`

- Source: [scholarly_translation/learning/generation.py](../../../../../scholarly_translation/learning/generation.py)
- Kind: python
- Lines: 675

## Module docstring

> LEARN builder C: one Luna generation role, deterministic validation.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, check_id, fingerprint, require, unwrap_json_fence, validate_catalog, validate_generated, validate_plan, validate_recap, word_count` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 15, via relative)
- `from .dictionary import DICTIONARY_VERSION` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 43, via relative) (inside a function)
- `from .dictionary import instructions` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 150, via relative) (inside a function)
- `from .vocabulary import proposal_item` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 419, via relative) (inside a function)
- `from .dictionary import parse_entries` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 582, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 9)
- `json` (lines 11)
- `pathlib` (lines 13)
- `re` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/install_check.py](install_check.py.md) (line 7, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 22, import)
- [tests/learning/test_learning_cumulative.py](../../tests/learning/test_learning_cumulative.py.md) (line 15, import)
- [tests/learning/test_learning_dictionary.py](../../tests/learning/test_learning_dictionary.py.md) (line 9, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 14, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 13, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 8, import)
- [tests/learning/test_learning_generation.py](../../tests/learning/test_learning_generation.py.md) (line 8, import)
- [tests/learning/test_learning_open_vocabulary.py](../../tests/learning/test_learning_open_vocabulary.py.md) (line 8, import)
- [tests/learning/test_learning_salvage.py](../../tests/learning/test_learning_salvage.py.md) (line 7, import)
- [tests/translate/test_prompt_fixes.py](../../tests/translate/test_prompt_fixes.py.md) (line 7, import)

## Top-level constants

- `DEFAULT_MODEL`
- `DEFAULT_PROVIDER`
- `NOTEBOOK_LEARNED_LIMIT`
- `NOTEBOOK_PROMPT_VERSION`
- `PACING_FLOOR_WORDS`
- `PROMPT_VERSION`
- `_ALLOWED_WARNING_CODES`
- `_DATA_SECTIONS_MARKER`
- `_EDIT_FIELDS`
- `_INSTRUCTIONS_MARKER`
- `_PROMPT_ASSET_PATH`

## Classes and functions

- **function `_prompt_version`** [L35-39]: `def _prompt_version(plan, notebook=False)`
- **function `_chunk_prompt_version`** [L42-44]: `def _chunk_prompt_version(plan, dictionary, notebook=False)`
- **function `_load_instructions`** [L47-54]: `def _load_instructions(plan, notebook=False)`
- **function `_section_text`** [L57-62]: `def _section_text(text, heading, keep_heading)` - One ``## `` section of a prompt asset: from ``heading`` up to the next ``## `` heading.
- **function `_section`** [L65-66]: `def _section(label, value)`
- **function `book_notebook`** [L69-89]: `def book_notebook(plans, index, plan, learner, catalog, new_words_used=0)` - The book ledger sent with passage ``index`` (policy@3): local word totals from
- **function `new_foreign_words`** [L92-96]: `def new_foreign_words(chunk, plan)` - Foreign words this accepted chunk spent on items new to the learner.
- **function `_check_notebook`** [L99-102]: `def _check_notebook(plan, notebook)`
- **function `build_request`** [L105-165]: `def build_request(plan, catalog, context='', dictionary_needed=None, notebook=None)` - Returns (prompt_string, input_hash). Pure; makes no model call.
- **function `_grounded_entries`** [L168-187]: `def _grounded_entries(entries, edits, pool_key, text_field)`
- **function `_whole_word`** [L190-193]: `def _whole_word(text, start, end)`
- **function `_resolve_span`** [L196-216]: `def _resolve_span(text, start, end, original, taken)` - Where ``original`` stands in ``text``: the given offsets when they match a free
- **function `_checked_edit`** [L219-274]: `def _checked_edit(raw_edit, units_by_id, items_by_id, selected_ids, limits, taken=None)` - One validated edit; raises LearningError. With ``taken`` (lenient parsing) a
- **function `_narrowed_edit`** [L277-306]: `def _narrowed_edit(raw_edit)` - The edit without whole-word Hebrew context the model repeated around its foreign
- **function `_lenient_edit`** [L309-322]: `def _lenient_edit(raw_edit, units_by_id, items_by_id, selected_ids, limits, taken)` - ``_checked_edit`` that retries an unacceptable foreign surface once without
- **function `_remapped_recap`** [L325-344]: `def _remapped_recap(recap, index_map)` - Lenient recap: entries keep only accepted edits' indexes (renumbered); a
- **function `_local_ref`** [L347-350]: `def _local_ref(value)` - A proposal's local reference: any short string (it is remapped to a stable ID).
- **function `parse_response`** [L353-607]: `def parse_response(raw, plan, catalog, input_hash, provider=DEFAULT_PROVIDER, model=DEFAULT_MODEL, dictionary_known=None, notebook=None, report=None)` - JSON + structural validation. Returns (GeneratedChunk, recap_proposal).
- **function `generate_chunk`** [L610-622]: `def generate_chunk(plan, catalog, context='', *, controlled_generate, provider=DEFAULT_PROVIDER, model=DEFAULT_MODEL)` - Builds the request, calls controlled_generate exactly once, validates the reply.
- **function `build_chapter_recap`** [L625-675]: `def build_chapter_recap(chapter_id, accepted_chunks, proposed_entries)` - Deterministic local merge of accepted-chunk recap proposals. No model call.

