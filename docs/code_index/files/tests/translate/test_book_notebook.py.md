# `tests/translate/test_book_notebook.py`

- Source: [tests/translate/test_book_notebook.py](../../../../../tests/translate/test_book_notebook.py)
- Kind: python
- Lines: 459

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 6, via unique basename)
- `from scholarly_translation.budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 277, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `copy` (lines 1)
- `json` (lines 2)
- `time` (lines 3)
- `unittest` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `resp`** [L9-10]: `def resp(ops=None, summary='A chapter happened.', story='So far.')`
- **function `add`** [L13-16]: `def add(title, tags=('name',), **kw)`
- **function `words`** [L19-20]: `def words(text)`
- **class `BookNotebookTests(unittest.TestCase)`** [L23-416]
- **method `BookNotebookTests.setUp`** [L24-25]: `def setUp(self)`
- **test `BookNotebookTests.test_new_notebook_validates`** [L27-29]: `def test_new_notebook_validates(self)`
- **test `BookNotebookTests.test_validate_rejects_bad`** [L31-45]: `def test_validate_rejects_bad(self)`
- **test `BookNotebookTests.test_bounds_clamped`** [L47-65]: `def test_bounds_clamped(self)`
- **test `BookNotebookTests.test_long_story_is_kept_whole_and_trimmed_not_dropped_in_excerpt`** [L67-76]: `def test_long_story_is_kept_whole_and_trimmed_not_dropped_in_excerpt(self)`
- **test `BookNotebookTests.test_deterministic_ids_stable_across_updates`** [L78-87]: `def test_deterministic_ids_stable_across_updates(self)`
- **test `BookNotebookTests.test_tolerant_parsing`** [L89-94]: `def test_tolerant_parsing(self)`
- **test `BookNotebookTests.test_garbage_unparsed`** [L96-102]: `def test_garbage_unparsed(self)`
- **test `BookNotebookTests.test_partial_bad_ops_skipped`** [L104-111]: `def test_partial_bad_ops_skipped(self)`
- **test `BookNotebookTests.test_changed_rendering_never_disappears`** [L113-130]: `def test_changed_rendering_never_disappears(self)`
- **test `BookNotebookTests.test_update_supersede_dedupe`** [L132-148]: `def test_update_supersede_dedupe(self)`
- **test `BookNotebookTests.test_the_old_title_of_a_retitled_entry_names_a_new_one`** [L150-160]: `def test_the_old_title_of_a_retitled_entry_names_a_new_one(self)`
- **test `BookNotebookTests.test_a_long_summary_leaves_room_for_the_story`** [L162-168]: `def test_a_long_summary_leaves_room_for_the_story(self)`
- **test `BookNotebookTests.test_match_terms_in_decomposed_text`** [L170-172]: `def test_match_terms_in_decomposed_text(self)`
- **test `BookNotebookTests.test_pinned_and_human_protected`** [L174-183]: `def test_pinned_and_human_protected(self)`
- **test `BookNotebookTests.test_input_not_mutated`** [L185-193]: `def test_input_not_mutated(self)`
- **test `BookNotebookTests.test_entry_cap`** [L195-203]: `def test_entry_cap(self)`
- **test `BookNotebookTests.test_history_bounded`** [L205-210]: `def test_history_bounded(self)`
- **method `BookNotebookTests._book`** [L212-225]: `def _book(self)`
- **test `BookNotebookTests.test_retrieval_priority`** [L227-238]: `def test_retrieval_priority(self)`
- **test `BookNotebookTests.test_story_share_leaves_room_for_matching_entries`** [L240-250]: `def test_story_share_leaves_room_for_matching_entries(self)`
- **test `BookNotebookTests.test_entries_for_text_lists_only_relevant_entries`** [L252-260]: `def test_entries_for_text_lists_only_relevant_entries(self)`
- **test `BookNotebookTests.test_budget_truncates_lowest_priority_first`** [L262-272]: `def test_budget_truncates_lowest_priority_first(self)`
- **test `BookNotebookTests.test_default_counter_budget`** [L274-278]: `def test_default_counter_budget(self)`
- **test `BookNotebookTests.test_cjk_substring`** [L280-285]: `def test_cjk_substring(self)`
- **test `BookNotebookTests.test_markdown`** [L287-296]: `def test_markdown(self)`
- **test `BookNotebookTests.test_prompt_build`** [L298-303]: `def test_prompt_build(self)`
- **test `BookNotebookTests.test_extract_stray_closer_repaired`** [L309-321]: `def test_extract_stray_closer_repaired(self)`
- **test `BookNotebookTests.test_extract_limits_and_inner_op_never_returned`** [L323-338]: `def test_extract_limits_and_inner_op_never_returned(self)`
- **test `BookNotebookTests.test_missing_keys_warn_and_names_raw`** [L340-358]: `def test_missing_keys_warn_and_names_raw(self)`
- **test `BookNotebookTests.test_entry_line_with_id`** [L360-367]: `def test_entry_line_with_id(self)`
- **test `BookNotebookTests.test_keep_story_never_trims_but_entries_bounded`** [L369-385]: `def test_keep_story_never_trims_but_entries_bounded(self)`
- **test `BookNotebookTests.test_story_share_default`** [L387-388]: `def test_story_share_default(self)`
- **test `BookNotebookTests.test_names_table_placeholder`** [L390-399]: `def test_names_table_placeholder(self)`
- **test `BookNotebookTests.test_performance`** [L401-416]: `def test_performance(self)`
- **class `VoiceEntriesTests(unittest.TestCase)`** [L419-455] - BOOK-VOICE: register and key words become ordinary global notebook entries.
- **test `VoiceEntriesTests.test_entries_added_without_mutation`** [L425-436]: `def test_entries_added_without_mutation(self)`
- **test `VoiceEntriesTests.test_rendered_for_translation`** [L438-442]: `def test_rendered_for_translation(self)`
- **test `VoiceEntriesTests.test_repeat_updates_instead_of_duplicating`** [L444-448]: `def test_repeat_updates_instead_of_duplicating(self)`
- **test `VoiceEntriesTests.test_nothing_usable`** [L450-455]: `def test_nothing_usable(self)`

