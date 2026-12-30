# `tests/ui/test_automation_1_contract.py`

- Source: [tests/ui/test_automation_1_contract.py](../../../../../tests/ui/test_automation_1_contract.py)
- Kind: python
- Lines: 102

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 7, via unique basename)
- `from scholarly_translation.models.adapter import _anthropic_usage, OpenAITextGenerationAdapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 8, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 9, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, PersistentBudget, RuntimeCache` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.translation import build_translation_request, _check_prompt_fits` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 13, via unique basename)
- `from scholarly_translation.review.review_qa import build_chapter_qa_request, run_chapter_qa, ReviewQARequestError` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate.document_draft import extract_structure` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 16, via unique basename)

### External (third-party)

- `reportlab` (lines 17)

### Standard library

- `pathlib` (lines 3)
- `tempfile` (lines 1)
- `textwrap` (lines 18)
- `types` (lines 4)
- `unittest` (lines 2, 5)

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

- **class `AutomationFoundationContractTests(unittest.TestCase)`** [L21-102]
- **test `AutomationFoundationContractTests.test_default_sol_effort_is_supported_and_other_model_omits_effort`** [L22-33]: `def test_default_sol_effort_is_supported_and_other_model_omits_effort(self)`
- **test `AutomationFoundationContractTests.test_empty_encoding_cache_never_opens_network`** [L35-46]: `def test_empty_encoding_cache_never_opens_network(self)`
- **test `AutomationFoundationContractTests.test_configured_long_unit_and_prompt_fit_without_legacy_limits`** [L48-63]: `def test_configured_long_unit_and_prompt_fit_without_legacy_limits(self)`
- **test `AutomationFoundationContractTests.test_qa_that_does_not_fit_calls_no_provider`** [L65-71]: `def test_qa_that_does_not_fit_calls_no_provider(self)`
- **test `AutomationFoundationContractTests.test_128k_task_ceiling_with_distinct_role_caps_and_alias_price`** [L73-88]: `def test_128k_task_ceiling_with_distinct_role_caps_and_alias_price(self)`
- **test `AutomationFoundationContractTests.test_malformed_anthropic_cache_usage_retains_unknown`** [L90-93]: `def test_malformed_anthropic_cache_usage_retains_unknown(self)`
- **test `AutomationFoundationContractTests.test_incomplete_openai_preserves_raw_but_is_not_a_draft`** [L95-102]: `def test_incomplete_openai_preserves_raw_but_is_not_a_draft(self)`

