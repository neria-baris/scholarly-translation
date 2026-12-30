# `tests/learning/test_learning_http.py`

- Source: [tests/learning/test_learning_http.py](../../../../../tests/learning/test_learning_http.py)
- Kind: python
- Lines: 166

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.settings import build_configuration` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 114, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `http` (lines 6)
- `json` (lines 1)
- `pathlib` (lines 2)
- `tempfile` (lines 3)
- `threading` (lines 4)
- `unittest` (lines 5, 7)
- `urllib` (lines 8, 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_import import _completed_job_snapshot, _hebrew_epub_bytes` (line 13): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_import.py`
- `from learning.test_learning_integration import Adapter, configuration, source` (line 14): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `LearningHttpTests(unittest.TestCase)`** [L17-166]
- **method `LearningHttpTests.setUp`** [L18-31]: `def setUp(self)`
- **method `LearningHttpTests.post`** [L33-42]: `def post(self, path, data, *, token='test-token', origin=None, raw=False)`
- **test `LearningHttpTests.test_token_and_origin_guards_cover_learning_routes`** [L44-48]: `def test_token_and_origin_guards_cover_learning_routes(self)`
- **test `LearningHttpTests.test_grammar_notebook_route_is_guarded_and_makes_no_call`** [L50-55]: `def test_grammar_notebook_route_is_guarded_and_makes_no_call(self)`
- **test `LearningHttpTests.test_import_upload_and_state_never_send_provider_calls`** [L57-65]: `def test_import_upload_and_state_never_send_provider_calls(self)`
- **test `LearningHttpTests.test_rename_and_delete_book_routes`** [L67-75]: `def test_rename_and_delete_book_routes(self)`
- **test `LearningHttpTests.test_handoff_is_server_snapshot_and_unfinished_job_refused`** [L77-86]: `def test_handoff_is_server_snapshot_and_unfinished_job_refused(self)`
- **test `LearningHttpTests.test_missing_key_prevents_any_learning_job`** [L88-93]: `def test_missing_key_prevents_any_learning_job(self)`
- **test `LearningHttpTests.test_reader_forwards_display_choice_without_starting_generation`** [L95-100]: `def test_reader_forwards_display_choice_without_starting_generation(self)`
- **test `LearningHttpTests.test_language_selection_and_help_use_the_learning_boundary`** [L102-111]: `def test_language_selection_and_help_use_the_learning_boundary(self)`
- **test `LearningHttpTests.test_resume_forwards_explicit_user_options`** [L113-124]: `def test_resume_forwards_explicit_user_options(self)`
- **test `LearningHttpTests.test_prepare_forwards_initial_chapter_setting`** [L126-132]: `def test_prepare_forwards_initial_chapter_setting(self)`
- **test `LearningHttpTests.test_legacy_home_and_wordlists_still_available`** [L134-142]: `def test_legacy_home_and_wordlists_still_available(self)`
- **test `LearningHttpTests.test_export_is_guarded_binary_download_without_api_key`** [L144-166]: `def test_export_is_guarded_binary_download_without_api_key(self)`

