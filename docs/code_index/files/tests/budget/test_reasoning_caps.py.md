# `tests/budget/test_reasoning_caps.py`

- Source: [tests/budget/test_reasoning_caps.py](../../../../../tests/budget/test_reasoning_caps.py)
- Kind: python
- Lines: 168

## Module docstring

> Offline regression for review reasoning starving the visible answer.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 10, via unique basename)
- `from scholarly_translation.review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../../scholarly_translation/review/cross_chapter_qa.py.md) (line 11, via unique basename)
- `from scholarly_translation.models import settings` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.adapter import OpenAITextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 14, via unique basename)
- `from scholarly_translation.budget.reasoning_budget import review_output_cap` -> [scholarly_translation/budget/reasoning_budget.py](../../scholarly_translation/budget/reasoning_budget.py.md) (line 15, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 17, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 18, via unique basename)

### External (third-party)

- `tests` (lines 19)

### Standard library

- `copy` (lines 2)
- `dataclasses` (lines 5)
- `pathlib` (lines 6)
- `tempfile` (lines 3)
- `types` (lines 7)
- `unittest` (lines 4, 8)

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

- `LUNA`
- `RECORDS`

## Classes and functions

- **function `config`** [L27-30]: `def config(effort)`
- **class `ReasoningCapTests(unittest.TestCase)`** [L33-164]
- **test `ReasoningCapTests.test_levels_preserve_answer_space_and_increase_total`** [L34-42]: `def test_levels_preserve_answer_space_and_increase_total(self)`
- **test `ReasoningCapTests.test_implicit_defaults_match_adapter_and_legacy_none_is_unchanged`** [L44-59]: `def test_implicit_defaults_match_adapter_and_legacy_none_is_unchanged(self)`
- **test `ReasoningCapTests.test_declared_limit_cannot_silently_erase_answer_allowance`** [L61-68]: `def test_declared_limit_cannot_silently_erase_answer_allowance(self)`
- **test `ReasoningCapTests.test_context_guard_accounts_for_reasoning_and_cross_review_uses_it`** [L70-81]: `def test_context_guard_accounts_for_reasoning_and_cross_review_uses_it(self)`
- **test `ReasoningCapTests.test_preview_includes_same_review_caps_and_extra_cost`** [L83-93]: `def test_preview_includes_same_review_caps_and_extra_cost(self)`
- **test `ReasoningCapTests.test_saved_plan_refresh_preserves_units_context_and_pause`** [L95-115]: `def test_saved_plan_refresh_preserves_units_context_and_pause(self)`
- **test `ReasoningCapTests.test_actual_openai_payload_reserves_headroom_and_recheck_replays`** [L117-118]: `def test_actual_openai_payload_reserves_headroom_and_recheck_replays(self)`
- **test `ReasoningCapTests.test_insufficient_budget_blocks_before_provider_call`** [L120-121]: `def test_insufficient_budget_blocks_before_provider_call(self)`
- **method `ReasoningCapTests._dispatch`** [L123-164]: `def _dispatch(self, hard, blocked=False)`

