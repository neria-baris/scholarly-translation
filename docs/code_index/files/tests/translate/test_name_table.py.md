# `tests/translate/test_name_table.py`

- Source: [tests/translate/test_name_table.py](../../../../../tests/translate/test_name_table.py)
- Kind: python
- Lines: 351

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 5, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 1)
- `json` (lines 2)
- `unittest` (lines 3)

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

- **function `merged`** [L13-15]: `def merged(*entries, origin='prepass')`
- **class `TableTests(unittest.TestCase)`** [L18-43]
- **test `TableTests.test_new_valid`** [L19-20]: `def test_new_valid(self)`
- **test `TableTests.test_validate_errors`** [L22-43]: `def test_validate_errors(self)`
- **class `CandidateTests(unittest.TestCase)`** [L46-91]
- **test `CandidateTests.test_sequences_and_words`** [L50-57]: `def test_sequences_and_words(self)`
- **test `CandidateTests.test_sentence_initial_common_word_dropped`** [L59-61]: `def test_sentence_initial_common_word_dropped(self)`
- **test `CandidateTests.test_sentence_initial_kept_without_lowercase_form`** [L63-65]: `def test_sentence_initial_kept_without_lowercase_form(self)`
- **test `CandidateTests.test_non_initial_kept_even_with_lowercase_form`** [L67-69]: `def test_non_initial_kept_even_with_lowercase_form(self)`
- **test `CandidateTests.test_min_count_limit_order`** [L71-75]: `def test_min_count_limit_order(self)`
- **test `CandidateTests.test_across_texts_and_newline_breaks_sequence`** [L77-80]: `def test_across_texts_and_newline_breaks_sequence(self)`
- **test `CandidateTests.test_uncased_language`** [L82-86]: `def test_uncased_language(self)`
- **test `CandidateTests.test_snippet_bounded`** [L88-91]: `def test_snippet_bounded(self)`
- **class `PromptTests(unittest.TestCase)`** [L94-123]
- **test `PromptTests.test_build`** [L97-106]: `def test_build(self)`
- **test `PromptTests.test_none_defaults`** [L108-112]: `def test_none_defaults(self)`
- **test `PromptTests.test_placeholder_injection_safe`** [L114-117]: `def test_placeholder_injection_safe(self)`
- **test `PromptTests.test_candidates_without_snippet_and_old_function_gone`** [L119-123]: `def test_candidates_without_snippet_and_old_function_gone(self)`
- **class `ParseTests(unittest.TestCase)`** [L126-154]
- **test `ParseTests.test_parse_names`** [L127-142]: `def test_parse_names(self)`
- **test `ParseTests.test_prepass_response`** [L144-154]: `def test_prepass_response(self)`
- **class `MergeTests(unittest.TestCase)`** [L157-205]
- **test `MergeTests.test_add_and_no_mutation`** [L158-166]: `def test_add_and_no_mutation(self)`
- **test `MergeTests.test_existing_wins_on_collision`** [L168-178]: `def test_existing_wins_on_collision(self)`
- **test `MergeTests.test_identical_hebrew_conflict_added`** [L180-186]: `def test_identical_hebrew_conflict_added(self)`
- **test `MergeTests.test_distinct_hebrew_no_conflict`** [L188-190]: `def test_distinct_hebrew_no_conflict(self)`
- **test `MergeTests.test_invalid_item_ignored_and_bad_origin`** [L192-197]: `def test_invalid_item_ignored_and_bad_origin(self)`
- **test `MergeTests.test_table_full`** [L199-205]: `def test_table_full(self)`
- **class `RenderTests(unittest.TestCase)`** [L208-262]
- **test `RenderTests.test_empty`** [L209-210]: `def test_empty(self)`
- **test `RenderTests.test_line_format`** [L212-217]: `def test_line_format(self)`
- **test `RenderTests.test_text_filter_whole_word_case_sensitive`** [L219-225]: `def test_text_filter_whole_word_case_sensitive(self)`
- **test `RenderTests.test_text_filter_cjk`** [L227-240]: `def test_text_filter_cjk(self)`
- **test `RenderTests.test_markdown`** [L242-249]: `def test_markdown(self)`
- **test `RenderTests.test_budget_truncation`** [L251-258]: `def test_budget_truncation(self)`
- **test `RenderTests.test_invalid_table`** [L260-262]: `def test_invalid_table(self)`
- **class `NiqqudTests(unittest.TestCase)`** [L265-298] - EXPORT-NIQQUD: prose is unvocalized, so NAMES shows plain forms except where they collide.
- **test `NiqqudTests.test_plain_form`** [L268-271]: `def test_plain_form(self)`
- **test `NiqqudTests.test_vocalized_form_rendered_plain`** [L273-278]: `def test_vocalized_form_rendered_plain(self)`
- **test `NiqqudTests.test_niqqud_kept_where_plain_forms_collide`** [L280-286]: `def test_niqqud_kept_where_plain_forms_collide(self)`
- **test `NiqqudTests.test_vav_doubling_counts_as_collision`** [L288-293]: `def test_vav_doubling_counts_as_collision(self)`
- **test `NiqqudTests.test_stored_table_unchanged`** [L295-298]: `def test_stored_table_unchanged(self)`
- **class `VoiceTests(unittest.TestCase)`** [L301-347] - BOOK-VOICE: the first source-pass step also asks for register and key words.
- **method `VoiceTests.prompt`** [L304-306]: `def prompt(self, profile='literary', ask_voice=False)`
- **test `VoiceTests.test_only_first_step_asks`** [L308-318]: `def test_only_first_step_asks(self)`
- **test `VoiceTests.test_parse_voice`** [L320-330]: `def test_parse_voice(self)`
- **test `VoiceTests.test_parse_voice_absent_or_broken`** [L332-335]: `def test_parse_voice_absent_or_broken(self)`
- **test `VoiceTests.test_parse_voice_bounds`** [L337-342]: `def test_parse_voice_bounds(self)`
- **test `VoiceTests.test_names_parsing_unchanged_by_voice`** [L344-347]: `def test_names_parsing_unchanged_by_voice(self)`

