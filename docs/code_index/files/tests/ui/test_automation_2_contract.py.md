# `tests/ui/test_automation_2_contract.py`

- Source: [tests/ui/test_automation_2_contract.py](../../../../../tests/ui/test_automation_2_contract.py)
- Kind: python
- Lines: 73

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 7, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentJobs, extract_structure` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 8, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 9, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 10, via unique basename)

### External (third-party)

- `reportlab` (lines 6)

### Standard library

- `pathlib` (lines 4)
- `tempfile` (lines 1)
- `textwrap` (lines 2)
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

- none

## Classes and functions

- **function `configuration`** [L13-23]: `def configuration(output=2048, qa_context=30000)`
- **class `ChapterAutomationContractTests(unittest.TestCase)`** [L26-73]
- **method `ChapterAutomationContractTests.setUp`** [L27-39]: `def setUp(self)`
- **test `ChapterAutomationContractTests.test_output_capacity_splits_instead_of_clamping_oversized_output`** [L41-48]: `def test_output_capacity_splits_instead_of_clamping_oversized_output(self)`
- **test `ChapterAutomationContractTests.test_risk_based_review_routes_negation_and_quantifier_without_note`** [L50-55]: `def test_risk_based_review_routes_negation_and_quantifier_without_note(self)`
- **test `ChapterAutomationContractTests.test_actual_hebrew_qa_group_that_cannot_fit_fails_before_dispatch`** [L57-62]: `def test_actual_hebrew_qa_group_that_cannot_fit_fails_before_dispatch(self)`
- **test `ChapterAutomationContractTests.test_pause_resume_are_job_operations_not_only_unused_journal_flags`** [L64-66]: `def test_pause_resume_are_job_operations_not_only_unused_journal_flags(self)`
- **test `ChapterAutomationContractTests.test_heavier_qa_model_has_preflight_groups_and_role_token_counts`** [L68-73]: `def test_heavier_qa_model_has_preflight_groups_and_role_token_counts(self)`

