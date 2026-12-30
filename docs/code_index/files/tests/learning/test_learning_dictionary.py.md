# `tests/learning/test_learning_dictionary.py`

- Source: [tests/learning/test_learning_dictionary.py](../../../../../tests/learning/test_learning_dictionary.py)
- Kind: python
- Lines: 169

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.archive import _dictionary, _dictionary_md` -> [scholarly_translation/learning/archive.py](../../scholarly_translation/learning/archive.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError, validate_generated` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.dictionary import dictionary_view, woven_sentence` -> [scholarly_translation/learning/dictionary.py](../../scholarly_translation/learning/dictionary.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.generation import build_request, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 10, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 1)
- `pathlib` (lines 2)
- `tempfile` (lines 3)
- `unittest` (lines 4)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_generation import catalog, plan, valid_payload` (line 12): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_generation.py`
- `from learning.test_learning_integration import Adapter, configuration, is_lesson, source` (line 13): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `BONJOUR`
- `MAISON`

## Classes and functions

- **function `with_entries`** [L22-25]: `def with_entries(entries, payload=None)`
- **class `DictionaryParsingTests(unittest.TestCase)`** [L28-100]
- **test `DictionaryParsingTests.test_request_lists_needed_items_only_when_enabled`** [L29-36]: `def test_request_lists_needed_items_only_when_enabled(self)`
- **test `DictionaryParsingTests.test_entry_for_used_item_is_kept_and_versioned`** [L38-42]: `def test_entry_for_used_item_is_kept_and_versioned(self)`
- **test `DictionaryParsingTests.test_unused_known_grammar_and_invalid_entries_are_dropped_without_rejecting_the_chunk`** [L44-59]: `def test_unused_known_grammar_and_invalid_entries_are_dropped_without_rejecting_the_chunk(self)`
- **test `DictionaryParsingTests.test_field_is_refused_when_not_enabled_and_contract_checks_usage`** [L61-69]: `def test_field_is_refused_when_not_enabled_and_contract_checks_usage(self)`
- **test `DictionaryParsingTests.test_view_merges_first_entry_and_woven_examples`** [L71-84]: `def test_view_merges_first_entry_and_woven_examples(self)`
- **test `DictionaryParsingTests.test_personal_dictionary_files_include_the_entry`** [L86-100]: `def test_personal_dictionary_files_include_the_entry(self)`
- **class `EntryAdapter(Adapter)`** [L103-118] - Fake provider that writes an entry for every item listed as needed.
- **method `EntryAdapter.__init__`** [L105-107]: `def __init__(self, service)`
- **method `EntryAdapter.generate`** [L109-118]: `def generate(self, prompt, model)`
- **class `DictionaryServiceTests(unittest.TestCase)`** [L121-165]
- **method `DictionaryServiceTests.setUp`** [L122-127]: `def setUp(self)`
- **test `DictionaryServiceTests.test_entry_once_per_item_reaches_progress_and_notebook`** [L129-153]: `def test_entry_once_per_item_reaches_progress_and_notebook(self)`
- **test `DictionaryServiceTests.test_jobs_without_the_flag_send_the_previous_prompt`** [L155-165]: `def test_jobs_without_the_flag_send_the_previous_prompt(self)`

