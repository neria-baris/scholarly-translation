# `scholarly_translation/learning/archive.py`

- Source: [scholarly_translation/learning/archive.py](../../../../../scholarly_translation/learning/archive.py)
- Kind: python
- Lines: 283

## Module docstring

> Local personal dictionary and immutable chapter grammar archive.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, SUPPORTED_LANGUAGE_CODES, check_id, require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 19, via relative)
- `from .dictionary import dictionary_entry` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 77, via relative) (inside a function)
- `from .lesson import validate_lesson` -> [scholarly_translation/learning/lesson.py](lesson.py.md) (line 160, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `copy` (lines 10)
- `json` (lines 11)
- `os` (lines 12)
- `pathlib` (lines 16)
- `re` (lines 13)
- `threading` (lines 14)
- `urllib` (lines 17)
- `uuid` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/service.py](service.py.md) (line 19, import)
- [tests/learning/test_learning_archive.py](../../tests/learning/test_learning_archive.py.md) (line 11, import)
- [tests/learning/test_learning_archive.py](../../tests/learning/test_learning_archive.py.md) (line 80, import)
- [tests/learning/test_learning_archive.py](../../tests/learning/test_learning_archive.py.md) (line 180, import)
- [tests/learning/test_learning_dictionary.py](../../tests/learning/test_learning_dictionary.py.md) (line 6, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 9, import)

## Top-level constants

- `GENDER_HE`
- `PART_OF_SPEECH_HE`
- `_ARCHIVE_LOCK`

## Classes and functions

- **function `_safe_path`** [L24-30]: `def _safe_path(root, *parts)`
- **function `_filename_id`** [L33-39]: `def _filename_id(value)`
- **function `_atomic_text`** [L42-55]: `def _atomic_text(path, text)`
- **function `_json_text`** [L58-59]: `def _json_text(value)`
- **function `_rows`** [L62-92]: `def _rows(rows, language)`
- **function `_dictionary`** [L102-120]: `def _dictionary(language, progress)`
- **function `_dictionary_md`** [L123-148]: `def _dictionary_md(record)`
- **function `_chapter_record`** [L151-191]: `def _chapter_record(language, chapter)`
- **function `_chapter_md`** [L194-225]: `def _chapter_md(record)`
- **function `_save_personal_archive`** [L228-272]: `def _save_personal_archive(root, language, progress, chapter=None)` - Save a dictionary snapshot and, if given, one immutable received recap.
- **function `save_personal_archive`** [L275-283]: `def save_personal_archive(root, language, progress, chapter=None)` - Atomically save each file and serialize chapter identity checks locally.

