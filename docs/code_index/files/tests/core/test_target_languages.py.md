# `tests/core/test_target_languages.py`

- Source: [tests/core/test_target_languages.py](../../../../../tests/core/test_target_languages.py)
- Kind: python
- Lines: 358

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
- `from scholarly_translation.export import epub` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 271, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 25, 26)

### Standard library

- `json` (lines 3)
- `pathlib` (lines 7)
- `re` (lines 4)
- `tempfile` (lines 5)
- `types` (lines 8)
- `unittest` (lines 6)
- `xml` (lines 272)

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

- **function `all_prompt_texts`** [L33-55]: `def all_prompt_texts()` - Every model-facing prompt template and prompt constant, localized for the active pack.
- **class `PackTests(unittest.TestCase)`** [L58-100]
- **test `PackTests.test_available_packs_hebrew_first`** [L59-67]: `def test_available_packs_hebrew_first(self)`
- **test `PackTests.test_default_and_context`** [L69-76]: `def test_default_and_context(self)`
- **test `PackTests.test_unknown_pack_and_token_fail_loudly`** [L78-83]: `def test_unknown_pack_and_token_fail_loudly(self)`
- **test `PackTests.test_empty_fragment_removes_its_line`** [L85-90]: `def test_empty_fragment_removes_its_line(self)`
- **test `PackTests.test_every_template_token_exists_in_every_pack`** [L92-100]: `def test_every_template_token_exists_in_every_pack(self)`
- **class `LocalizedPromptTests(unittest.TestCase)`** [L103-135]
- **test `LocalizedPromptTests.test_hebrew_prompts_keep_hebrew_rules`** [L104-113]: `def test_hebrew_prompts_keep_hebrew_rules(self)`
- **test `LocalizedPromptTests.test_english_prompts_have_no_hebrew_rules`** [L115-135]: `def test_english_prompts_have_no_hebrew_rules(self)`
- **class `ValidatorTests(unittest.TestCase)`** [L138-173]
- **method `ValidatorTests._parse`** [L141-144]: `def _parse(self, translation)`
- **test `ValidatorTests.test_english_target_accepts_english_and_rejects_hebrew_or_copies`** [L146-155]: `def test_english_target_accepts_english_and_rejects_hebrew_or_copies(self)`
- **test `ValidatorTests.test_review_requests_and_formal_check_follow_the_pack`** [L157-165]: `def test_review_requests_and_formal_check_follow_the_pack(self)`
- **test `ValidatorTests.test_name_table_accepts_target_letters`** [L167-173]: `def test_name_table_accepts_target_letters(self)`
- **class `OutputCheckTests(unittest.TestCase)`** [L176-245]
- **method `OutputCheckTests.types`** [L183-184]: `def types(self, target, **kw)`
- **test `OutputCheckTests.test_clean_translation_has_no_findings`** [L186-189]: `def test_clean_translation_has_no_findings(self)`
- **test `OutputCheckTests.test_length_ratio`** [L191-194]: `def test_length_ratio(self)`
- **test `OutputCheckTests.test_sentence_count`** [L196-197]: `def test_sentence_count(self)`
- **test `OutputCheckTests.test_copied_source_run`** [L199-204]: `def test_copied_source_run(self)`
- **test `OutputCheckTests.test_added_dash_is_a_note_only`** [L206-209]: `def test_added_dash_is_a_note_only(self)`
- **test `OutputCheckTests.test_names_with_prefix_vav_and_niqqud`** [L211-219]: `def test_names_with_prefix_vav_and_niqqud(self)`
- **test `OutputCheckTests.test_japanese_source_names`** [L221-225]: `def test_japanese_source_names(self)`
- **test `OutputCheckTests.test_english_names_and_terms`** [L227-235]: `def test_english_names_and_terms(self)`
- **test `OutputCheckTests.test_findings_have_the_formal_shape`** [L237-240]: `def test_findings_have_the_formal_shape(self)`
- **test `OutputCheckTests.test_unit_findings_feed_the_review_trigger`** [L242-245]: `def test_unit_findings_feed_the_review_trigger(self)`
- **class `SettingsAndExportTests(unittest.TestCase)`** [L248-278]
- **method `SettingsAndExportTests.settings`** [L249-253]: `def settings(self, **extra)`
- **test `SettingsAndExportTests.test_english_target_needs_the_configured_model`** [L255-263]: `def test_english_target_needs_the_configured_model(self)`
- **test `SettingsAndExportTests.test_detected_source_equal_to_target_is_rejected`** [L265-268]: `def test_detected_source_equal_to_target_is_rejected(self)`
- **test `SettingsAndExportTests.test_epub_language_and_direction`** [L270-278]: `def test_epub_language_and_direction(self)`
- **function `chapter`** [L281-283]: `def chapter(i)`
- **class `EnglishRunTests(unittest.TestCase)`** [L289-354] - A whole book through the chapter pipeline with English as the target language.
- **method `EnglishRunTests.setUpClass`** [L293-299]: `def setUpClass(cls)` decorators: @classmethod
- **method `EnglishRunTests.tearDownClass`** [L302-303]: `def tearDownClass(cls)` decorators: @classmethod
- **test `EnglishRunTests.test_full_mock_run_into_english`** [L305-354]: `def test_full_mock_run_into_english(self)`

