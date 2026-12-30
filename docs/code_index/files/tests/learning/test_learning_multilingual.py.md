# `tests/learning/test_learning_multilingual.py`

- Source: [tests/learning/test_learning_multilingual.py](../../../../../tests/learning/test_learning_multilingual.py)
- Kind: python
- Lines: 199

## Module docstring

> Five-language lifecycle fixtures; one controlled fake call per chunk.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, fixture_source, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 11, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `dataclasses` (lines 179)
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

- **function `butterfly_book`** [L18-23]: `def butterfly_book(book_id='butterflies', chapters=2)`
- **class `ProposalAdapter`** [L26-64]
- **method `ProposalAdapter.__init__`** [L27-29]: `def __init__(self, service, pause=False)`
- **method `ProposalAdapter.factory`** [L31-33]: `def factory(self, role, request)`
- **method `ProposalAdapter.generate`** [L35-64]: `def generate(self, prompt, model)`
- **class `MultilingualLifecycleTests(unittest.TestCase)`** [L67-195]
- **method `MultilingualLifecycleTests.setUp`** [L68-73]: `def setUp(self)`
- **method `MultilingualLifecycleTests.prepare`** [L75-78]: `def prepare(self, adapter, book_id='butterflies')`
- **test `MultilingualLifecycleTests.test_six_languages_grow_recur_and_keep_separate_history`** [L80-125]: `def test_six_languages_grow_recur_and_keep_separate_history(self)`
- **test `MultilingualLifecycleTests.test_active_language_selection_persists_without_generation`** [L127-136]: `def test_active_language_selection_persists_without_generation(self)`
- **test `MultilingualLifecycleTests.test_pause_restart_retains_definitions_and_abandon_does_not_promote`** [L138-157]: `def test_pause_restart_retains_definitions_and_abandon_does_not_promote(self)`
- **test `MultilingualLifecycleTests.test_received_grammar_is_archived_with_the_actual_examples_before_completion`** [L159-195]: `def test_received_grammar_is_archived_with_the_actual_examples_before_completion(self)`

