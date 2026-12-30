# `tests/learning/test_learning_multilingual.py`

- Source: [tests/learning/test_learning_multilingual.py](../../../../../tests/learning/test_learning_multilingual.py)
- Kind: python
- Lines: 200

## Module docstring

> Five-language lifecycle fixtures; one controlled fake call per chunk.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 11, via unique basename)

### External (third-party)

- `tests` (lines 13)

### Standard library

- `copy` (lines 2)
- `dataclasses` (lines 180)
- `json` (lines 3)
- `pathlib` (lines 4)
- `re` (lines 5)
- `tempfile` (lines 6)
- `unittest` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_integration import configuration, is_lesson, lesson_reply` (line 12): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `FORMS`

## Classes and functions

- **function `butterfly_book`** [L19-24]: `def butterfly_book(book_id='butterflies', chapters=2)`
- **class `ProposalAdapter`** [L27-65]
- **method `ProposalAdapter.__init__`** [L28-30]: `def __init__(self, service, pause=False)`
- **method `ProposalAdapter.factory`** [L32-34]: `def factory(self, role, request)`
- **method `ProposalAdapter.generate`** [L36-65]: `def generate(self, prompt, model)`
- **class `MultilingualLifecycleTests(unittest.TestCase)`** [L68-196]
- **method `MultilingualLifecycleTests.setUp`** [L69-74]: `def setUp(self)`
- **method `MultilingualLifecycleTests.prepare`** [L76-79]: `def prepare(self, adapter, book_id='butterflies')`
- **test `MultilingualLifecycleTests.test_six_languages_grow_recur_and_keep_separate_history`** [L81-126]: `def test_six_languages_grow_recur_and_keep_separate_history(self)`
- **test `MultilingualLifecycleTests.test_active_language_selection_persists_without_generation`** [L128-137]: `def test_active_language_selection_persists_without_generation(self)`
- **test `MultilingualLifecycleTests.test_pause_restart_retains_definitions_and_abandon_does_not_promote`** [L139-158]: `def test_pause_restart_retains_definitions_and_abandon_does_not_promote(self)`
- **test `MultilingualLifecycleTests.test_received_grammar_is_archived_with_the_actual_examples_before_completion`** [L160-196]: `def test_received_grammar_is_archived_with_the_actual_examples_before_completion(self)`

