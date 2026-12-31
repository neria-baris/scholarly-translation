# `tests/learning/test_learning_frontmatter.py`

- Source: [tests/learning/test_learning_frontmatter.py](../../../../../tests/learning/test_learning_frontmatter.py)
- Kind: python
- Lines: 168

## Module docstring

> Prefix exclusion is durable and free, while retaining complete book coverage.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.generation import book_notebook` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 10, via unique basename)
- `from scholarly_translation.learning.controls import surrounding_context` -> [scholarly_translation/learning/controls.py](../../scholarly_translation/learning/controls.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.export import _validate` -> [scholarly_translation/learning/export.py](../../scholarly_translation/learning/export.py.md) (line 102, via unique basename) (inside a function)
- `from scholarly_translation.learning.importer import import_hebrew_epub` -> [scholarly_translation/learning/importer.py](../../scholarly_translation/learning/importer.py.md) (line 112, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `tempfile` (lines 3)
- `unittest` (lines 4, 5)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_multilingual import ProposalAdapter, butterfly_book` (line 12): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_multilingual.py`
- `from learning.test_learning_integration import configuration` (line 13): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`
- `from learning.test_learning_epub_preserve import epub, chapter, NS` (line 111): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_epub_preserve.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `FrontmatterTests(unittest.TestCase)`** [L16-164]
- **method `FrontmatterTests.setUp`** [L17-26]: `def setUp(self)`
- **method `FrontmatterTests.prepare`** [L28-33]: `def prepare(self)`
- **test `FrontmatterTests.test_excluded_prefix_has_no_calls_exposures_or_lesson_and_survives_restart`** [L35-63]: `def test_excluded_prefix_has_no_calls_exposures_or_lesson_and_survives_restart(self)`
- **test `FrontmatterTests.test_learning_allowance_and_context_ignore_prefix`** [L65-75]: `def test_learning_allowance_and_context_ignore_prefix(self)`
- **test `FrontmatterTests.test_skipped_chapters_are_not_saved_one_by_one`** [L77-87]: `def test_skipped_chapters_are_not_saved_one_by_one(self)`
- **test `FrontmatterTests.test_invalid_counts_do_not_claim_session`** [L89-94]: `def test_invalid_counts_do_not_claim_session(self)`
- **test `FrontmatterTests.test_setting_and_pass_through_cannot_be_changed`** [L96-108]: `def test_setting_and_pass_through_cannot_be_changed(self)`
- **test `FrontmatterTests.test_preserved_epub_keeps_prefix_plain_and_adds_only_body_recap`** [L110-129]: `def test_preserved_epub_keeps_prefix_plain_and_adds_only_body_recap(self)`
- **test `FrontmatterTests.test_new_book_with_prior_vocabulary_can_skip_prefix`** [L131-142]: `def test_new_book_with_prior_vocabulary_can_skip_prefix(self)`
- **test `FrontmatterTests.test_paused_restart_resumes_only_body_and_recovers_pinned_prefix`** [L144-155]: `def test_paused_restart_resumes_only_body_and_recovers_pinned_prefix(self)`
- **test `FrontmatterTests.test_crash_before_job_checkpoint_rebuilds_excluded_plans`** [L157-164]: `def test_crash_before_job_checkpoint_rebuilds_excluded_plans(self)`

