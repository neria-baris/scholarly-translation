# `tests/translate/test_lit_budget_prompts.py`

- Source: [tests/translate/test_lit_budget_prompts.py](../../../../../tests/translate/test_lit_budget_prompts.py)
- Kind: python
- Lines: 195

## Module docstring

> LIT-NOTEBOOK component D: mandatory budget, sharper literary prompts, literary risk triggers.

## Imports

### Internal (repo files)

- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 7, via unique basename)
- `from scholarly_translation.review import semantic_review` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 8, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs, MAX_BUDGET_USD, validate_settings` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 9, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate.translation_profiles import PROMPT_VERSIONS, style_profile_text` -> [scholarly_translation/translate/translation_profiles.py](../../scholarly_translation/translate/translation_profiles.py.md) (line 13, via unique basename)
- `from scholarly_translation.review.human_review import REVIEW_REQUIRED_TRIGGER_TYPES` -> [scholarly_translation/review/human_review.py](../../scholarly_translation/review/human_review.py.md) (line 184, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `math` (lines 2)
- `pathlib` (lines 5)
- `tempfile` (lines 3)
- `unittest` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from translate.test_document_draft import MOCK_MODEL_CONFIG` (line 15): `scholarly_translation/translate/__init__.py`, `tests/translate/test_document_draft.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `HEBREW`
- `PASS_TEXT`
- `SOURCE`

## Classes and functions

- **function `_configured`** [L22-25]: `def _configured(**extra)`
- **class `MandatoryBudgetTests(unittest.TestCase)`** [L28-77]
- **test `MandatoryBudgetTests.test_no_code_ceiling_constant`** [L29-30]: `def test_no_code_ceiling_constant(self)`
- **test `MandatoryBudgetTests.test_configured_requires_budget`** [L32-35]: `def test_configured_requires_budget(self)`
- **test `MandatoryBudgetTests.test_every_invalid_budget_form_rejected_for_configured`** [L37-41]: `def test_every_invalid_budget_form_rejected_for_configured(self)`
- **test `MandatoryBudgetTests.test_no_upper_bound`** [L43-46]: `def test_no_upper_bound(self)`
- **test `MandatoryBudgetTests.test_auto_works_without_budget_but_given_budget_must_be_valid`** [L48-55]: `def test_auto_works_without_budget_but_given_budget_must_be_valid(self)`
- **test `MandatoryBudgetTests.test_preview_and_start_require_budget`** [L57-65]: `def test_preview_and_start_require_budget(self)`
- **test `MandatoryBudgetTests.test_ui_has_no_default_or_ceiling`** [L67-77]: `def test_ui_has_no_default_or_ceiling(self)`
- **class `PromptRenderTests(unittest.TestCase)`** [L80-157]
- **method `PromptRenderTests._prompt`** [L81-90]: `def _prompt(self, **kwargs)`
- **test `PromptRenderTests.test_chapter_qa_renders_without_notebook`** [L92-95]: `def test_chapter_qa_renders_without_notebook(self)`
- **test `PromptRenderTests.test_chapter_qa_renders_with_notebook`** [L97-100]: `def test_chapter_qa_renders_with_notebook(self)`
- **test `PromptRenderTests.test_legacy_render_without_placeholder_value_is_empty_marker`** [L102-106]: `def test_legacy_render_without_placeholder_value_is_empty_marker(self)`
- **test `PromptRenderTests.test_notebook_changes_input_hash_only_when_present`** [L108-113]: `def test_notebook_changes_input_hash_only_when_present(self)`
- **test `PromptRenderTests.test_notebook_must_be_string`** [L115-117]: `def test_notebook_must_be_string(self)`
- **test `PromptRenderTests.test_prompt_texts_mention_new_checks`** [L119-126]: `def test_prompt_texts_mention_new_checks(self)`
- **test `PromptRenderTests.test_literary_style_guidance_and_version_bump`** [L128-157]: `def test_literary_style_guidance_and_version_bump(self)`
- **class `LiteraryTriggerTests(unittest.TestCase)`** [L160-191]
- **method `LiteraryTriggerTests._types`** [L164-165]: `def _types(self, unit, profile)`
- **test `LiteraryTriggerTests.test_literary_triggers_fire_on_dialogue_and_markers`** [L167-169]: `def test_literary_triggers_fire_on_dialogue_and_markers(self)`
- **test `LiteraryTriggerTests.test_deterministic`** [L171-174]: `def test_deterministic(self)`
- **test `LiteraryTriggerTests.test_plain_prose_has_no_literary_triggers`** [L176-177]: `def test_plain_prose_has_no_literary_triggers(self)`
- **test `LiteraryTriggerTests.test_scholarly_and_default_unchanged`** [L179-181]: `def test_scholarly_and_default_unchanged(self)`
- **test `LiteraryTriggerTests.test_literary_types_are_not_human_review_required`** [L183-186]: `def test_literary_types_are_not_human_review_required(self)`
- **test `LiteraryTriggerTests.test_bounded`** [L188-191]: `def test_bounded(self)`

