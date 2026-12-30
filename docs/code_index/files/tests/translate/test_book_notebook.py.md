# `tests/translate/test_book_notebook.py`

- Source: [tests/translate/test_book_notebook.py](../../../../../tests/translate/test_book_notebook.py)
- Kind: python
- Lines: 435

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 6, via unique basename)
- `from scholarly_translation.budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 253, via unique basename) (inside a function)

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
- **class `BookNotebookTests(unittest.TestCase)`** [L23-392]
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
- **test `BookNotebookTests.test_pinned_and_human_protected`** [L150-159]: `def test_pinned_and_human_protected(self)`
- **test `BookNotebookTests.test_input_not_mutated`** [L161-169]: `def test_input_not_mutated(self)`
- **test `BookNotebookTests.test_entry_cap`** [L171-179]: `def test_entry_cap(self)`
- **test `BookNotebookTests.test_history_bounded`** [L181-186]: `def test_history_bounded(self)`
- **method `BookNotebookTests._book`** [L188-201]: `def _book(self)`
- **test `BookNotebookTests.test_retrieval_priority`** [L203-214]: `def test_retrieval_priority(self)`
- **test `BookNotebookTests.test_story_share_leaves_room_for_matching_entries`** [L216-226]: `def test_story_share_leaves_room_for_matching_entries(self)`
- **test `BookNotebookTests.test_entries_for_text_lists_only_relevant_entries`** [L228-236]: `def test_entries_for_text_lists_only_relevant_entries(self)`
- **test `BookNotebookTests.test_budget_truncates_lowest_priority_first`** [L238-248]: `def test_budget_truncates_lowest_priority_first(self)`
- **test `BookNotebookTests.test_default_counter_budget`** [L250-254]: `def test_default_counter_budget(self)`
- **test `BookNotebookTests.test_cjk_substring`** [L256-261]: `def test_cjk_substring(self)`
- **test `BookNotebookTests.test_markdown`** [L263-272]: `def test_markdown(self)`
- **test `BookNotebookTests.test_prompt_build`** [L274-279]: `def test_prompt_build(self)`
- **test `BookNotebookTests.test_extract_stray_closer_repaired`** [L285-297]: `def test_extract_stray_closer_repaired(self)`
- **test `BookNotebookTests.test_extract_limits_and_inner_op_never_returned`** [L299-314]: `def test_extract_limits_and_inner_op_never_returned(self)`
- **test `BookNotebookTests.test_missing_keys_warn_and_names_raw`** [L316-334]: `def test_missing_keys_warn_and_names_raw(self)`
- **test `BookNotebookTests.test_entry_line_with_id`** [L336-343]: `def test_entry_line_with_id(self)`
- **test `BookNotebookTests.test_keep_story_never_trims_but_entries_bounded`** [L345-361]: `def test_keep_story_never_trims_but_entries_bounded(self)`
- **test `BookNotebookTests.test_story_share_default`** [L363-364]: `def test_story_share_default(self)`
- **test `BookNotebookTests.test_names_table_placeholder`** [L366-375]: `def test_names_table_placeholder(self)`
- **test `BookNotebookTests.test_performance`** [L377-392]: `def test_performance(self)`
- **class `VoiceEntriesTests(unittest.TestCase)`** [L395-431] - BOOK-VOICE: register and key words become ordinary global notebook entries.
- **test `VoiceEntriesTests.test_entries_added_without_mutation`** [L401-412]: `def test_entries_added_without_mutation(self)`
- **test `VoiceEntriesTests.test_rendered_for_translation`** [L414-418]: `def test_rendered_for_translation(self)`
- **test `VoiceEntriesTests.test_repeat_updates_instead_of_duplicating`** [L420-424]: `def test_repeat_updates_instead_of_duplicating(self)`
- **test `VoiceEntriesTests.test_nothing_usable`** [L426-431]: `def test_nothing_usable(self)`

