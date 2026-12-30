# `tests/learning/test_learning_open_vocabulary.py`

- Source: [tests/learning/test_learning_open_vocabulary.py](../../../../../tests/learning/test_learning_open_vocabulary.py)
- Kind: python
- Lines: 130

## Module docstring

> Proposal admission, grounding, legacy prompts and immutable definitions.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError, new_learner, validate_learner` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.generation import build_request, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.vocabulary import effective_catalog` -> [scholarly_translation/learning/vocabulary.py](../../scholarly_translation/learning/vocabulary.py.md) (line 9, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `json` (lines 3)
- `unittest` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_generation import catalog, plan` (line 10): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_generation.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `OpenVocabularyTests(unittest.TestCase)`** [L13-126]
- **method `OpenVocabularyTests.setUp`** [L14-26]: `def setUp(self)`
- **method `OpenVocabularyTests.parse`** [L28-29]: `def parse(self)`
- **test `OpenVocabularyTests.test_stable_ids_grounded_recap_and_definition_hash`** [L31-42]: `def test_stable_ids_grounded_recap_and_definition_hash(self)`
- **test `OpenVocabularyTests.test_invalid_proposals_never_enter_history`** [L44-68]: `def test_invalid_proposals_never_enter_history(self)`
- **test `OpenVocabularyTests.test_new_density_and_combined_quotas_trim_edits`** [L70-89]: `def test_new_density_and_combined_quotas_trim_edits(self)`
- **test `OpenVocabularyTests.test_conflicting_definitions_are_not_overwritten`** [L91-105]: `def test_conflicting_definitions_are_not_overwritten(self)`
- **test `OpenVocabularyTests.test_frequency_hints_are_bounded_and_legacy_assets_unchanged`** [L107-126]: `def test_frequency_hints_are_bounded_and_legacy_assets_unchanged(self)`

