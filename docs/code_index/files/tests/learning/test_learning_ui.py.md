# `tests/learning/test_learning_ui.py`

- Source: [tests/learning/test_learning_ui.py](../../../../../tests/learning/test_learning_ui.py)
- Kind: python
- Lines: 200

## Module docstring

> LEARN builder D: offline static contract checks for the learning UI.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `pathlib` (lines 9)
- `re` (lines 7)
- `unittest` (lines 8)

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

- `ROOT`

## Classes and functions

- **class `LearningHtmlTests(unittest.TestCase)`** [L14-44]
- **method `LearningHtmlTests.setUp`** [L15-16]: `def setUp(self)`
- **test `LearningHtmlTests.test_rtl_hebrew_page`** [L18-20]: `def test_rtl_hebrew_page(self)`
- **test `LearningHtmlTests.test_config_token_injection_like_ui_html`** [L22-25]: `def test_config_token_injection_like_ui_html(self)`
- **test `LearningHtmlTests.test_upload_input_accepts_epub_only`** [L27-28]: `def test_upload_input_accepts_epub_only(self)`
- **test `LearningHtmlTests.test_no_source_text_or_path_literals`** [L30-34]: `def test_no_source_text_or_path_literals(self)`
- **test `LearningHtmlTests.test_gloss_panel_starts_hidden_and_is_opt_in_per_occurrence`** [L36-39]: `def test_gloss_panel_starts_hidden_and_is_opt_in_per_occurrence(self)`
- **test `LearningHtmlTests.test_progress_panel_markup_present`** [L41-44]: `def test_progress_panel_markup_present(self)`
- **class `LearningJsTests(unittest.TestCase)`** [L47-133]
- **method `LearningJsTests.setUp`** [L48-49]: `def setUp(self)`
- **test `LearningJsTests.test_uses_ui_token_header`** [L51-52]: `def test_uses_ui_token_header(self)`
- **test `LearningJsTests.test_never_stores_api_key`** [L54-58]: `def test_never_stores_api_key(self)`
- **test `LearningJsTests.test_completion_id_is_stable_per_session_not_a_secret`** [L60-63]: `def test_completion_id_is_stable_per_session_not_a_secret(self)`
- **test `LearningJsTests.test_imports_query_job_id_once_and_strips_it`** [L65-68]: `def test_imports_query_job_id_once_and_strips_it(self)`
- **test `LearningJsTests.test_click_gloss_is_separate_escaped_keyboard_accessible_and_optional`** [L70-75]: `def test_click_gloss_is_separate_escaped_keyboard_accessible_and_optional(self)`
- **test `LearningJsTests.test_recap_rendered_through_textcontent_only`** [L77-82]: `def test_recap_rendered_through_textcontent_only(self)`
- **test `LearningJsTests.test_progress_panel_handles_missing_progress_field`** [L84-89]: `def test_progress_panel_handles_missing_progress_field(self)`
- **test `LearningJsTests.test_progress_milestone_is_not_a_fixed_ceiling`** [L91-94]: `def test_progress_milestone_is_not_a_fixed_ceiling(self)`
- **test `LearningJsTests.test_vocabulary_distinguishes_words_and_grammar_and_is_searchable`** [L96-99]: `def test_vocabulary_distinguishes_words_and_grammar_and_is_searchable(self)`
- **test `LearningJsTests.test_vocabulary_distinguishes_saved_from_current_book`** [L101-105]: `def test_vocabulary_distinguishes_saved_from_current_book(self)`
- **test `LearningJsTests.test_effort_levels_make_no_gloss_mode_claim`** [L107-110]: `def test_effort_levels_make_no_gloss_mode_claim(self)`
- **test `LearningJsTests.test_language_switch_and_new_book_are_available_during_active_learning`** [L112-118]: `def test_language_switch_and_new_book_are_available_during_active_learning(self)`
- **test `LearningJsTests.test_progress_includes_each_active_book`** [L120-122]: `def test_progress_includes_each_active_book(self)`
- **test `LearningJsTests.test_explicit_completion_action`** [L124-126]: `def test_explicit_completion_action(self)`
- **test `LearningJsTests.test_routes_present`** [L128-133]: `def test_routes_present(self)`
- **class `LearningCssTests(unittest.TestCase)`** [L136-143]
- **test `LearningCssTests.test_file_exists_and_non_empty`** [L137-143]: `def test_file_exists_and_non_empty(self)`
- **class `UiHtmlLearningLinkTests(unittest.TestCase)`** [L146-158]
- **method `UiHtmlLearningLinkTests.setUp`** [L147-148]: `def setUp(self)`
- **test `UiHtmlLearningLinkTests.test_separate_window_link_present`** [L150-153]: `def test_separate_window_link_present(self)`
- **test `UiHtmlLearningLinkTests.test_existing_panels_preserved`** [L155-158]: `def test_existing_panels_preserved(self)`
- **class `UiJsLibraryHandoffTests(unittest.TestCase)`** [L161-181]
- **method `UiJsLibraryHandoffTests.setUp`** [L162-163]: `def setUp(self)`
- **test `UiJsLibraryHandoffTests.test_transfer_action_wired_without_source_text_in_url`** [L165-168]: `def test_transfer_action_wired_without_source_text_in_url(self)`
- **test `UiJsLibraryHandoffTests.test_fallback_link_when_popup_blocked`** [L170-176]: `def test_fallback_link_when_popup_blocked(self)`
- **test `UiJsLibraryHandoffTests.test_existing_handlers_preserved`** [L178-181]: `def test_existing_handlers_preserved(self)`
- **class `WordlistConstraintTests(unittest.TestCase)`** [L184-196]
- **test `WordlistConstraintTests.test_wordlist_links_cover_all_six_languages`** [L185-189]: `def test_wordlist_links_cover_all_six_languages(self)`
- **test `WordlistConstraintTests.test_frontmatter_start_selection_and_reader_default`** [L191-196]: `def test_frontmatter_start_selection_and_reader_default(self)`

