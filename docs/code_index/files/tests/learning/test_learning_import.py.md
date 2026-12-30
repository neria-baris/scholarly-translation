# `tests/learning/test_learning_import.py`

- Source: [tests/learning/test_learning_import.py](../../../../../tests/learning/test_learning_import.py)
- Kind: python
- Lines: 204

## Module docstring

> Tests for learning_import.py (LEARN-1 builder B): Hebrew EPUB and
> translation-library-snapshot import into an independent LearningSource.
> Synthetic EPUBs are built inline (zipfile) rather than reusing another
> module's fixture, per the builder B prompt.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, validate_source` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 12, via unique basename)
- `from scholarly_translation.learning.importer import import_hebrew_epub, import_translation_job, title_from_filename` -> [scholarly_translation/learning/importer.py](../../scholarly_translation/learning/importer.py.md) (line 13, via unique basename)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `io` (lines 8)
- `unittest` (lines 9)
- `zipfile` (lines 10)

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

- `FOREIGN_PARAGRAPH`
- `HEBREW_HEADING`
- `HEBREW_PARAGRAPH_1`
- `HEBREW_PARAGRAPH_2`

## Classes and functions

- **function `_write`** [L21-25]: `def _write(archive, name, data)`
- **function `_epub_bytes`** [L28-59]: `def _epub_bytes(chapters, title='כותרת מקור', language='he')` - chapters: list of xhtml body-inner-html strings, one per spine item.
- **function `_hebrew_epub_bytes`** [L62-65]: `def _hebrew_epub_bytes()`
- **class `ImportHebrewEpubTests(unittest.TestCase)`** [L68-113]
- **test `ImportHebrewEpubTests.test_valid_hebrew_epub_produces_ordered_source`** [L69-78]: `def test_valid_hebrew_epub_produces_ordered_source(self)`
- **test `ImportHebrewEpubTests.test_malicious_markup_stays_inert_text`** [L80-85]: `def test_malicious_markup_stays_inert_text(self)`
- **test `ImportHebrewEpubTests.test_empty_epub_rejected`** [L87-90]: `def test_empty_epub_rejected(self)`
- **test `ImportHebrewEpubTests.test_damaged_epub_rejected`** [L92-94]: `def test_damaged_epub_rejected(self)`
- **test `ImportHebrewEpubTests.test_wrong_language_rejected`** [L96-99]: `def test_wrong_language_rejected(self)`
- **test `ImportHebrewEpubTests.test_mixed_script_hebrew_accepted`** [L101-104]: `def test_mixed_script_hebrew_accepted(self)`
- **test `ImportHebrewEpubTests.test_heading_and_order_stable_across_runs`** [L106-109]: `def test_heading_and_order_stable_across_runs(self)`
- **test `ImportHebrewEpubTests.test_default_book_id_derived_when_not_given`** [L111-113]: `def test_default_book_id_derived_when_not_given(self)`
- **function `_completed_job_snapshot`** [L116-129]: `def _completed_job_snapshot(job_id='aa11bb22cc33dd44ee55ff6677889900')`
- **class `ImportTranslationJobTests(unittest.TestCase)`** [L132-200]
- **test `ImportTranslationJobTests.test_non_hebrew_completed_target_rejected`** [L133-139]: `def test_non_hebrew_completed_target_rejected(self)`
- **test `ImportTranslationJobTests.test_short_chapters_in_one_spine_file_keep_recaps_boundaries`** [L141-144]: `def test_short_chapters_in_one_spine_file_keep_recaps_boundaries(self)`
- **test `ImportTranslationJobTests.test_completed_job_imports_current_target_text`** [L146-154]: `def test_completed_job_imports_current_target_text(self)`
- **test `ImportTranslationJobTests.test_title_matches_library_download_name`** [L156-166]: `def test_title_matches_library_download_name(self)`
- **test `ImportTranslationJobTests.test_unfinished_job_rejected`** [L168-173]: `def test_unfinished_job_rejected(self)`
- **test `ImportTranslationJobTests.test_missing_target_text_rejected`** [L175-180]: `def test_missing_target_text_rejected(self)`
- **test `ImportTranslationJobTests.test_later_original_edits_do_not_mutate_imported_copy`** [L182-189]: `def test_later_original_edits_do_not_mutate_imported_copy(self)`
- **test `ImportTranslationJobTests.test_long_paragraph_split_deterministically`** [L191-200]: `def test_long_paragraph_split_deterministically(self)`

