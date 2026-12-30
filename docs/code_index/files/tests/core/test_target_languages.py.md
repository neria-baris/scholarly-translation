# `tests/core/test_target_languages.py`

- Source: [tests/core/test_target_languages.py](../../../../../tests/core/test_target_languages.py)
- Kind: python
- Lines: 360

## Module docstring

> TARGET-LANGUAGES (audit/contracts/target_languages.md): packs, localized prompts, validators,
> deterministic output checks, settings, exports and a full mock run into English. Offline only.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../../scholarly_translation/review/cross_chapter_qa.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 14, via unique basename)
- `from scholarly_translation.review import output_checks` -> [scholarly_translation/review/output_checks.py](../../scholarly_translation/review/output_checks.py.md) (line 15, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 16, via unique basename)
- `from scholarly_translation.core import target_languages` -> [scholarly_translation/core/target_languages.py](../../scholarly_translation/core/target_languages.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate import translation_profiles` -> [scholarly_translation/translate/translation_profiles.py](../../scholarly_translation/translate/translation_profiles.py.md) (line 18, via unique basename)
- `from scholarly_translation.core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 19, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 20, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 21, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 22, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 23, via unique basename)
- `from scholarly_translation.export import epub` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 273, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 25, 26)

### Standard library

- `json` (lines 3)
- `pathlib` (lines 7)
- `re` (lines 4)
- `tempfile` (lines 5)
- `types` (lines 8)
- `unittest` (lines 6)
- `xml` (lines 274)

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

- `ENGLISH`
- `HEBREW_LETTER`
- `ROOT`
- `TEMPLATES`

## Classes and functions

- **function `all_prompt_texts`** [L33-57]: `def all_prompt_texts()` - Every model-facing prompt template and prompt constant, localized for the active pack.
- **class `PackTests(unittest.TestCase)`** [L60-102]
- **test `PackTests.test_available_packs_hebrew_first`** [L61-69]: `def test_available_packs_hebrew_first(self)`
- **test `PackTests.test_default_and_context`** [L71-78]: `def test_default_and_context(self)`
- **test `PackTests.test_unknown_pack_and_token_fail_loudly`** [L80-85]: `def test_unknown_pack_and_token_fail_loudly(self)`
- **test `PackTests.test_empty_fragment_removes_its_line`** [L87-92]: `def test_empty_fragment_removes_its_line(self)`
- **test `PackTests.test_every_template_token_exists_in_every_pack`** [L94-102]: `def test_every_template_token_exists_in_every_pack(self)`
- **class `LocalizedPromptTests(unittest.TestCase)`** [L105-137]
- **test `LocalizedPromptTests.test_hebrew_prompts_keep_hebrew_rules`** [L106-115]: `def test_hebrew_prompts_keep_hebrew_rules(self)`
- **test `LocalizedPromptTests.test_english_prompts_have_no_hebrew_rules`** [L117-137]: `def test_english_prompts_have_no_hebrew_rules(self)`
- **class `ValidatorTests(unittest.TestCase)`** [L140-175]
- **method `ValidatorTests._parse`** [L143-146]: `def _parse(self, translation)`
- **test `ValidatorTests.test_english_target_accepts_english_and_rejects_hebrew_or_copies`** [L148-157]: `def test_english_target_accepts_english_and_rejects_hebrew_or_copies(self)`
- **test `ValidatorTests.test_review_requests_and_formal_check_follow_the_pack`** [L159-167]: `def test_review_requests_and_formal_check_follow_the_pack(self)`
- **test `ValidatorTests.test_name_table_accepts_target_letters`** [L169-175]: `def test_name_table_accepts_target_letters(self)`
- **class `OutputCheckTests(unittest.TestCase)`** [L178-247]
- **method `OutputCheckTests.types`** [L185-186]: `def types(self, target, **kw)`
- **test `OutputCheckTests.test_clean_translation_has_no_findings`** [L188-191]: `def test_clean_translation_has_no_findings(self)`
- **test `OutputCheckTests.test_length_ratio`** [L193-196]: `def test_length_ratio(self)`
- **test `OutputCheckTests.test_sentence_count`** [L198-199]: `def test_sentence_count(self)`
- **test `OutputCheckTests.test_copied_source_run`** [L201-206]: `def test_copied_source_run(self)`
- **test `OutputCheckTests.test_added_dash_is_a_note_only`** [L208-211]: `def test_added_dash_is_a_note_only(self)`
- **test `OutputCheckTests.test_names_with_prefix_vav_and_niqqud`** [L213-221]: `def test_names_with_prefix_vav_and_niqqud(self)`
- **test `OutputCheckTests.test_japanese_source_names`** [L223-227]: `def test_japanese_source_names(self)`
- **test `OutputCheckTests.test_english_names_and_terms`** [L229-237]: `def test_english_names_and_terms(self)`
- **test `OutputCheckTests.test_findings_have_the_formal_shape`** [L239-242]: `def test_findings_have_the_formal_shape(self)`
- **test `OutputCheckTests.test_unit_findings_feed_the_review_trigger`** [L244-247]: `def test_unit_findings_feed_the_review_trigger(self)`
- **class `SettingsAndExportTests(unittest.TestCase)`** [L250-280]
- **method `SettingsAndExportTests.settings`** [L251-255]: `def settings(self, **extra)`
- **test `SettingsAndExportTests.test_english_target_needs_the_configured_model`** [L257-265]: `def test_english_target_needs_the_configured_model(self)`
- **test `SettingsAndExportTests.test_detected_source_equal_to_target_is_rejected`** [L267-270]: `def test_detected_source_equal_to_target_is_rejected(self)`
- **test `SettingsAndExportTests.test_epub_language_and_direction`** [L272-280]: `def test_epub_language_and_direction(self)`
- **function `chapter`** [L283-285]: `def chapter(i)`
- **class `EnglishRunTests(unittest.TestCase)`** [L291-356] - A whole book through the chapter pipeline with English as the target language.
- **method `EnglishRunTests.setUpClass`** [L295-301]: `def setUpClass(cls)` decorators: @classmethod
- **method `EnglishRunTests.tearDownClass`** [L304-305]: `def tearDownClass(cls)` decorators: @classmethod
- **test `EnglishRunTests.test_full_mock_run_into_english`** [L307-356]: `def test_full_mock_run_into_english(self)`

