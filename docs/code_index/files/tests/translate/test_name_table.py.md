# `tests/translate/test_name_table.py`

- Source: [tests/translate/test_name_table.py](../../../../../tests/translate/test_name_table.py)
- Kind: python
- Lines: 386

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
- **class `CandidateTests(unittest.TestCase)`** [L47-86]
- **test `CandidateTests.test_sequences_and_words`** [L51-57]: `def test_sequences_and_words(self)`
- **test `CandidateTests.test_sentence_initial_common_word_dropped`** [L59-61]: `def test_sentence_initial_common_word_dropped(self)`
- **test `CandidateTests.test_sentence_initial_kept_without_lowercase_form`** [L63-65]: `def test_sentence_initial_kept_without_lowercase_form(self)`
- **test `CandidateTests.test_non_initial_kept_even_with_lowercase_form`** [L67-69]: `def test_non_initial_kept_even_with_lowercase_form(self)`
- **test `CandidateTests.test_min_count_limit_order`** [L71-75]: `def test_min_count_limit_order(self)`
- **test `CandidateTests.test_across_texts_and_newline_breaks_sequence`** [L77-80]: `def test_across_texts_and_newline_breaks_sequence(self)`
- **test `CandidateTests.test_uncased_language`** [L82-86]: `def test_uncased_language(self)`
- **class `PromptTests(unittest.TestCase)`** [L89-116]
- **test `PromptTests.test_build`** [L92-101]: `def test_build(self)`
- **test `PromptTests.test_none_defaults`** [L103-107]: `def test_none_defaults(self)`
- **test `PromptTests.test_placeholder_injection_safe`** [L109-112]: `def test_placeholder_injection_safe(self)`
- **test `PromptTests.test_candidates_without_snippet_and_old_function_gone`** [L114-116]: `def test_candidates_without_snippet_and_old_function_gone(self)`
- **class `ParseTests(unittest.TestCase)`** [L119-147]
- **test `ParseTests.test_parse_names`** [L120-135]: `def test_parse_names(self)`
- **test `ParseTests.test_prepass_response`** [L137-147]: `def test_prepass_response(self)`
- **class `MergeTests(unittest.TestCase)`** [L150-213]
- **test `MergeTests.test_add_and_no_mutation`** [L151-159]: `def test_add_and_no_mutation(self)`
- **test `MergeTests.test_existing_wins_on_collision`** [L161-172]: `def test_existing_wins_on_collision(self)`
- **test `MergeTests.test_shared_surname_keeps_both_people`** [L174-182]: `def test_shared_surname_keeps_both_people(self)`
- **test `MergeTests.test_prompts_keep_short_forms_short`** [L184-186]: `def test_prompts_keep_short_forms_short(self)`
- **test `MergeTests.test_identical_hebrew_conflict_added`** [L188-194]: `def test_identical_hebrew_conflict_added(self)`
- **test `MergeTests.test_distinct_hebrew_no_conflict`** [L196-198]: `def test_distinct_hebrew_no_conflict(self)`
- **test `MergeTests.test_invalid_item_ignored_and_bad_origin`** [L200-205]: `def test_invalid_item_ignored_and_bad_origin(self)`
- **test `MergeTests.test_table_full`** [L207-213]: `def test_table_full(self)`
- **class `OccursTests(unittest.TestCase)`** [L216-232]
- **test `OccursTests.test_whole_words_and_no_pattern_work_for_absent_names`** [L217-223]: `def test_whole_words_and_no_pattern_work_for_absent_names(self)`
- **test `OccursTests.test_other_accent_characters_and_a_later_whole_word`** [L226-232]: `def test_other_accent_characters_and_a_later_whole_word(self)`
- **class `LongTitleTests(unittest.TestCase)`** [L235-240]
- **test `LongTitleTests.test_a_long_title_is_not_cut`** [L236-240]: `def test_a_long_title_is_not_cut(self)`
- **class `RenderTests(unittest.TestCase)`** [L243-297]
- **test `RenderTests.test_empty`** [L244-245]: `def test_empty(self)`
- **test `RenderTests.test_line_format`** [L247-252]: `def test_line_format(self)`
- **test `RenderTests.test_text_filter_whole_word_case_sensitive`** [L254-260]: `def test_text_filter_whole_word_case_sensitive(self)`
- **test `RenderTests.test_text_filter_cjk`** [L262-275]: `def test_text_filter_cjk(self)`
- **test `RenderTests.test_markdown`** [L277-284]: `def test_markdown(self)`
- **test `RenderTests.test_budget_truncation`** [L286-293]: `def test_budget_truncation(self)`
- **test `RenderTests.test_invalid_table`** [L295-297]: `def test_invalid_table(self)`
- **class `NiqqudTests(unittest.TestCase)`** [L300-333] - EXPORT-NIQQUD: prose is unvocalized, so NAMES shows plain forms except where they collide.
- **test `NiqqudTests.test_plain_form`** [L303-306]: `def test_plain_form(self)`
- **test `NiqqudTests.test_vocalized_form_rendered_plain`** [L308-313]: `def test_vocalized_form_rendered_plain(self)`
- **test `NiqqudTests.test_niqqud_kept_where_plain_forms_collide`** [L315-321]: `def test_niqqud_kept_where_plain_forms_collide(self)`
- **test `NiqqudTests.test_vav_doubling_counts_as_collision`** [L323-328]: `def test_vav_doubling_counts_as_collision(self)`
- **test `NiqqudTests.test_stored_table_unchanged`** [L330-333]: `def test_stored_table_unchanged(self)`
- **class `VoiceTests(unittest.TestCase)`** [L336-382] - BOOK-VOICE: the first source-pass step also asks for register and key words.
- **method `VoiceTests.prompt`** [L339-341]: `def prompt(self, profile='literary', ask_voice=False)`
- **test `VoiceTests.test_only_first_step_asks`** [L343-353]: `def test_only_first_step_asks(self)`
- **test `VoiceTests.test_parse_voice`** [L355-365]: `def test_parse_voice(self)`
- **test `VoiceTests.test_parse_voice_absent_or_broken`** [L367-370]: `def test_parse_voice_absent_or_broken(self)`
- **test `VoiceTests.test_parse_voice_bounds`** [L372-377]: `def test_parse_voice_bounds(self)`
- **test `VoiceTests.test_names_parsing_unchanged_by_voice`** [L379-382]: `def test_names_parsing_unchanged_by_voice(self)`

