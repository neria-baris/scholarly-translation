# `tests/learning/test_learning_archive.py`

- Source: [tests/learning/test_learning_archive.py](../../../../../tests/learning/test_learning_archive.py)
- Kind: python
- Lines: 206

## Module docstring

> Personal learning artifacts retain evidence without granting completion.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.archive import save_personal_archive, _safe_path` -> [scholarly_translation/learning/archive.py](../../scholarly_translation/learning/archive.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 12, via unique basename)
- `from scholarly_translation.learning import archive` -> [scholarly_translation/learning/archive.py](../../scholarly_translation/learning/archive.py.md) (line 80, via unique basename) (inside a function)
- `from scholarly_translation.learning.archive import _atomic_text` -> [scholarly_translation/learning/archive.py](../../scholarly_translation/learning/archive.py.md) (line 180, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `concurrent` (lines 3)
- `copy` (lines 2)
- `json` (lines 4)
- `pathlib` (lines 8)
- `tempfile` (lines 5)
- `threading` (lines 6)
- `unittest` (lines 7, 9)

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

- **function `progress`** [L15-19]: `def progress()`
- **function `chapter`** [L22-30]: `def chapter(chapter_id='chapter-1')`
- **class `PersonalArchiveTests(unittest.TestCase)`** [L33-202]
- **method `PersonalArchiveTests.setUp`** [L34-37]: `def setUp(self)`
- **test `PersonalArchiveTests.test_all_explanations_examples_and_unicode_retained_before_completion`** [L39-52]: `def test_all_explanations_examples_and_unicode_retained_before_completion(self)`
- **test `PersonalArchiveTests.test_dictionary_distinguishes_saved_and_current_without_mastery`** [L54-65]: `def test_dictionary_distinguishes_saved_and_current_without_mastery(self)`
- **test `PersonalArchiveTests.test_repeated_identical_chapter_is_immutable_and_missing_md_repaired`** [L67-77]: `def test_repeated_identical_chapter_is_immutable_and_missing_md_repaired(self)`
- **test `PersonalArchiveTests.test_unchanged_dictionary_is_not_rewritten`** [L79-90]: `def test_unchanged_dictionary_is_not_rewritten(self)`
- **test `PersonalArchiveTests.test_changed_explanation_or_book_identity_preserves_prior_artifact`** [L92-104]: `def test_changed_explanation_or_book_identity_preserves_prior_artifact(self)`
- **test `PersonalArchiveTests.test_chapters_are_separate_and_completed_snapshot_updates_only_dictionary`** [L106-118]: `def test_chapters_are_separate_and_completed_snapshot_updates_only_dictionary(self)`
- **test `PersonalArchiveTests.test_invalid_paths_rejected_and_windows_names_encoded`** [L120-135]: `def test_invalid_paths_rejected_and_windows_names_encoded(self)`
- **test `PersonalArchiveTests.test_inconsistent_source_reference_rejected_before_writes`** [L137-142]: `def test_inconsistent_source_reference_rejected_before_writes(self)`
- **test `PersonalArchiveTests.test_concurrent_conflicting_chapter_cannot_overwrite_evidence`** [L144-161]: `def test_concurrent_conflicting_chapter_cannot_overwrite_evidence(self)`
- **test `PersonalArchiveTests.test_atomic_failure_warns_without_truncating_old_dictionary`** [L163-171]: `def test_atomic_failure_warns_without_truncating_old_dictionary(self)`
- **test `PersonalArchiveTests.test_root_resolution_io_failure_uses_explicit_error`** [L173-177]: `def test_root_resolution_io_failure_uses_explicit_error(self)`
- **test `PersonalArchiveTests.test_partial_pair_failure_is_explicit_and_retry_repairs_it`** [L179-192]: `def test_partial_pair_failure_is_explicit_and_retry_repairs_it(self)`
- **test `PersonalArchiveTests.test_arbitrary_book_credentials_and_unused_definitions_not_archived`** [L194-202]: `def test_arbitrary_book_credentials_and_unused_definitions_not_archived(self)`

