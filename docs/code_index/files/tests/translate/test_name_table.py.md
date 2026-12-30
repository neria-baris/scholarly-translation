# `tests/translate/test_name_table.py`

- Source: [tests/translate/test_name_table.py](../../../../../tests/translate/test_name_table.py)
- Kind: python
- Lines: 377

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 6, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 1)
- `json` (lines 2)
- `unittest` (lines 3, 4)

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

- `SHAE`
- `WEN`
- `WOON`

## Classes and functions

- **function `merged`** [L14-16]: `def merged(*entries, origin='prepass')`
- **class `TableTests(unittest.TestCase)`** [L19-44]
- **test `TableTests.test_new_valid`** [L20-21]: `def test_new_valid(self)`
- **test `TableTests.test_validate_errors`** [L23-44]: `def test_validate_errors(self)`
- **class `CandidateTests(unittest.TestCase)`** [L47-92]
- **test `CandidateTests.test_sequences_and_words`** [L51-58]: `def test_sequences_and_words(self)`
- **test `CandidateTests.test_sentence_initial_common_word_dropped`** [L60-62]: `def test_sentence_initial_common_word_dropped(self)`
- **test `CandidateTests.test_sentence_initial_kept_without_lowercase_form`** [L64-66]: `def test_sentence_initial_kept_without_lowercase_form(self)`
- **test `CandidateTests.test_non_initial_kept_even_with_lowercase_form`** [L68-70]: `def test_non_initial_kept_even_with_lowercase_form(self)`
- **test `CandidateTests.test_min_count_limit_order`** [L72-76]: `def test_min_count_limit_order(self)`
- **test `CandidateTests.test_across_texts_and_newline_breaks_sequence`** [L78-81]: `def test_across_texts_and_newline_breaks_sequence(self)`
- **test `CandidateTests.test_uncased_language`** [L83-87]: `def test_uncased_language(self)`
- **test `CandidateTests.test_snippet_bounded`** [L89-92]: `def test_snippet_bounded(self)`
- **class `PromptTests(unittest.TestCase)`** [L95-124]
- **test `PromptTests.test_build`** [L98-107]: `def test_build(self)`
- **test `PromptTests.test_none_defaults`** [L109-113]: `def test_none_defaults(self)`
- **test `PromptTests.test_placeholder_injection_safe`** [L115-118]: `def test_placeholder_injection_safe(self)`
- **test `PromptTests.test_candidates_without_snippet_and_old_function_gone`** [L120-124]: `def test_candidates_without_snippet_and_old_function_gone(self)`
- **class `ParseTests(unittest.TestCase)`** [L127-155]
- **test `ParseTests.test_parse_names`** [L128-143]: `def test_parse_names(self)`
- **test `ParseTests.test_prepass_response`** [L145-155]: `def test_prepass_response(self)`
- **class `MergeTests(unittest.TestCase)`** [L158-221]
- **test `MergeTests.test_add_and_no_mutation`** [L159-167]: `def test_add_and_no_mutation(self)`
- **test `MergeTests.test_existing_wins_on_collision`** [L169-180]: `def test_existing_wins_on_collision(self)`
- **test `MergeTests.test_shared_surname_keeps_both_people`** [L182-190]: `def test_shared_surname_keeps_both_people(self)`
- **test `MergeTests.test_prompts_keep_short_forms_short`** [L192-194]: `def test_prompts_keep_short_forms_short(self)`
- **test `MergeTests.test_identical_hebrew_conflict_added`** [L196-202]: `def test_identical_hebrew_conflict_added(self)`
- **test `MergeTests.test_distinct_hebrew_no_conflict`** [L204-206]: `def test_distinct_hebrew_no_conflict(self)`
- **test `MergeTests.test_invalid_item_ignored_and_bad_origin`** [L208-213]: `def test_invalid_item_ignored_and_bad_origin(self)`
- **test `MergeTests.test_table_full`** [L215-221]: `def test_table_full(self)`
- **class `OccursTests(unittest.TestCase)`** [L224-231]
- **test `OccursTests.test_whole_words_and_no_pattern_work_for_absent_names`** [L225-231]: `def test_whole_words_and_no_pattern_work_for_absent_names(self)`
- **class `RenderTests(unittest.TestCase)`** [L234-288]
- **test `RenderTests.test_empty`** [L235-236]: `def test_empty(self)`
- **test `RenderTests.test_line_format`** [L238-243]: `def test_line_format(self)`
- **test `RenderTests.test_text_filter_whole_word_case_sensitive`** [L245-251]: `def test_text_filter_whole_word_case_sensitive(self)`
- **test `RenderTests.test_text_filter_cjk`** [L253-266]: `def test_text_filter_cjk(self)`
- **test `RenderTests.test_markdown`** [L268-275]: `def test_markdown(self)`
- **test `RenderTests.test_budget_truncation`** [L277-284]: `def test_budget_truncation(self)`
- **test `RenderTests.test_invalid_table`** [L286-288]: `def test_invalid_table(self)`
- **class `NiqqudTests(unittest.TestCase)`** [L291-324] - EXPORT-NIQQUD: prose is unvocalized, so NAMES shows plain forms except where they collide.
- **test `NiqqudTests.test_plain_form`** [L294-297]: `def test_plain_form(self)`
- **test `NiqqudTests.test_vocalized_form_rendered_plain`** [L299-304]: `def test_vocalized_form_rendered_plain(self)`
- **test `NiqqudTests.test_niqqud_kept_where_plain_forms_collide`** [L306-312]: `def test_niqqud_kept_where_plain_forms_collide(self)`
- **test `NiqqudTests.test_vav_doubling_counts_as_collision`** [L314-319]: `def test_vav_doubling_counts_as_collision(self)`
- **test `NiqqudTests.test_stored_table_unchanged`** [L321-324]: `def test_stored_table_unchanged(self)`
- **class `VoiceTests(unittest.TestCase)`** [L327-373] - BOOK-VOICE: the first source-pass step also asks for register and key words.
- **method `VoiceTests.prompt`** [L330-332]: `def prompt(self, profile='literary', ask_voice=False)`
- **test `VoiceTests.test_only_first_step_asks`** [L334-344]: `def test_only_first_step_asks(self)`
- **test `VoiceTests.test_parse_voice`** [L346-356]: `def test_parse_voice(self)`
- **test `VoiceTests.test_parse_voice_absent_or_broken`** [L358-361]: `def test_parse_voice_absent_or_broken(self)`
- **test `VoiceTests.test_parse_voice_bounds`** [L363-368]: `def test_parse_voice_bounds(self)`
- **test `VoiceTests.test_names_parsing_unchanged_by_voice`** [L370-373]: `def test_names_parsing_unchanged_by_voice(self)`

