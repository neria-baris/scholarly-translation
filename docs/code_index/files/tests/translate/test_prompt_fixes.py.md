# `tests/translate/test_prompt_fixes.py`

- Source: [tests/translate/test_prompt_fixes.py](../../../../../tests/translate/test_prompt_fixes.py)
- Kind: python
- Lines: 127

## Module docstring

> PROMPT-FIXES (audit/contracts/prompt_fixes.md): contradictions removed from the runtime prompts.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 5, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning import generation` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 7, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 8, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 9, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 3)
- `unittest` (lines 2)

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

- `HEBREW`
- `PROMPTS`
- `ROOT`
- `SOURCE`

## Classes and functions

- **class `TranslationPrefixTests(unittest.TestCase)`** [L17-32]
- **test `TranslationPrefixTests.test_guidelines_are_not_labelled_as_data`** [L18-24]: `def test_guidelines_are_not_labelled_as_data(self)`
- **test `TranslationPrefixTests.test_correction_prompt_keeps_everything_outside_the_issues`** [L26-32]: `def test_correction_prompt_keeps_everything_outside_the_issues(self)`
- **class `ReviewPromptTests(unittest.TestCase)`** [L35-92]
- **test `ReviewPromptTests.test_dash_rule_narrowed_everywhere`** [L36-42]: `def test_dash_rule_narrowed_everywhere(self)`
- **test `ReviewPromptTests.test_verdict_rule_matches_parser`** [L44-54]: `def test_verdict_rule_matches_parser(self)`
- **test `ReviewPromptTests.test_chapter_qa_maps_every_check_to_an_allowed_category`** [L56-62]: `def test_chapter_qa_maps_every_check_to_an_allowed_category(self)`
- **test `ReviewPromptTests.test_unit_review_checks_departures_not_inconsistency`** [L64-67]: `def test_unit_review_checks_departures_not_inconsistency(self)`
- **test `ReviewPromptTests.test_candidate_comparison_has_no_unfilled_placeholder`** [L69-74]: `def test_candidate_comparison_has_no_unfilled_placeholder(self)`
- **test `ReviewPromptTests.test_notebook_mode_replaces_the_persistent_state_task`** [L76-85]: `def test_notebook_mode_replaces_the_persistent_state_task(self)`
- **test `ReviewPromptTests.test_ground_span_accepts_json_escaped_copy`** [L87-92]: `def test_ground_span_accepts_json_escaped_copy(self)`
- **class `NotebookAndNamesPromptTests(unittest.TestCase)`** [L95-106]
- **test `NotebookAndNamesPromptTests.test_keeper_gives_chapter_number_and_language`** [L96-99]: `def test_keeper_gives_chapter_number_and_language(self)`
- **test `NotebookAndNamesPromptTests.test_voice_step_states_output_shape`** [L101-106]: `def test_voice_step_states_output_shape(self)`
- **class `LearningPromptTests(unittest.TestCase)`** [L109-123]
- **test `LearningPromptTests.test_each_version_sends_one_output_schema`** [L110-117]: `def test_each_version_sends_one_output_schema(self)`
- **test `LearningPromptTests.test_open_vocabulary_allows_the_dictionary_field`** [L119-123]: `def test_open_vocabulary_allows_the_dictionary_field(self)`

