# `tests/learning/test_learning_export_service.py`

- Source: [tests/learning/test_learning_export_service.py](../../../../../tests/learning/test_learning_export_service.py)
- Kind: python
- Lines: 120

## Module docstring

> Export is a read-only learning operation using the pinned prepared edition.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 10, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.assets import retain_epub` -> [scholarly_translation/learning/assets.py](../../scholarly_translation/learning/assets.py.md) (line 101, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `io` (lines 6)
- `json` (lines 2)
- `pathlib` (lines 3)
- `tempfile` (lines 4)
- `unittest` (lines 5, 8)
- `zipfile` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_integration import Adapter, configuration, source` (line 12): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`
- `from learning.test_learning_epub_preserve import epub` (line 13): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_epub_preserve.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `LearningExportServiceTests(unittest.TestCase)`** [L16-120]
- **method `LearningExportServiceTests.setUp`** [L17-25]: `def setUp(self)`
- **test `LearningExportServiceTests.test_export_has_no_cursor_completion_archive_or_model_side_effects`** [L27-40]: `def test_export_has_no_cursor_completion_archive_or_model_side_effects(self)`
- **test `LearningExportServiceTests.test_renamed_book_is_exported_under_its_new_name`** [L42-50]: `def test_renamed_book_is_exported_under_its_new_name(self)`
- **test `LearningExportServiceTests.test_completion_and_reopen_keep_the_same_exported_edition`** [L52-57]: `def test_completion_and_reopen_keep_the_same_exported_edition(self)`
- **test `LearningExportServiceTests.test_partial_and_corrupt_prepared_data_cannot_export`** [L59-78]: `def test_partial_and_corrupt_prepared_data_cannot_export(self)`
- **test `LearningExportServiceTests.test_real_import_prepare_preserve_export_keeps_assets_and_state`** [L80-98]: `def test_real_import_prepare_preserve_export_keeps_assets_and_state(self)`
- **test `LearningExportServiceTests.test_retained_asset_loss_errors_and_user_can_choose_text_export`** [L100-120]: `def test_retained_asset_loss_errors_and_user_can_choose_text_export(self)`

