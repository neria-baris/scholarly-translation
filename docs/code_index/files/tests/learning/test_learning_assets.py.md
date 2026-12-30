# `tests/learning/test_learning_assets.py`

- Source: [tests/learning/test_learning_assets.py](../../../../../tests/learning/test_learning_assets.py)
- Kind: python
- Lines: 91

## Module docstring

> Retained archives are immutable, hash-pinned and never silently discarded.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.assets import retain_epub, load_epub` -> [scholarly_translation/learning/assets.py](../../scholarly_translation/learning/assets.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.install_check import verify_learning_assets` -> [scholarly_translation/learning/install_check.py](../../scholarly_translation/learning/install_check.py.md) (line 10, via unique basename)
- `from scholarly_translation.learning.service import os` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 68, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `json` (lines 67)
- `pathlib` (lines 3)
- `tempfile` (lines 2)
- `unittest` (lines 4, 5)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_import import _hebrew_epub_bytes, _completed_job_snapshot` (line 11): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_import.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `LearningAssetTests(unittest.TestCase)`** [L14-91]
- **method `LearningAssetTests.setUp`** [L15-19]: `def setUp(self)`
- **test `LearningAssetTests.test_import_retains_exact_epub_and_reopen_keeps_pinned_copy`** [L21-31]: `def test_import_retains_exact_epub_and_reopen_keeps_pinned_copy(self)`
- **test `LearningAssetTests.test_corrupt_or_missing_retained_file_is_error_legacy_is_none`** [L33-48]: `def test_corrupt_or_missing_retained_file_is_error_legacy_is_none(self)`
- **test `LearningAssetTests.test_failed_asset_write_does_not_publish_book`** [L50-55]: `def test_failed_asset_write_does_not_publish_book(self)`
- **test `LearningAssetTests.test_translation_template_is_retained_and_install_check_is_read_only`** [L57-64]: `def test_translation_template_is_retained_and_install_check_is_read_only(self)`
- **test `LearningAssetTests.test_transient_windows_save_lock_retries_and_persistent_lock_keeps_previous`** [L66-91]: `def test_transient_windows_save_lock_retries_and_persistent_lock_keeps_previous(self)`

