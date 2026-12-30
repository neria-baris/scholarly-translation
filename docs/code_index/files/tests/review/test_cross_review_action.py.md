# `tests/review/test_cross_review_action.py`

- Source: [tests/review/test_cross_review_action.py](../../../../../tests/review/test_cross_review_action.py)
- Kind: python
- Lines: 140

## Module docstring

> Cross-chapter review action for an existing book: backend, HTTP, UI and help text.
> Offline: chapter_pipeline.enable_cross_review / cross_review_available are patched
> (the conductor provides them); nothing is sent to a provider.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 12, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 4)
- `pathlib` (lines 6)
- `unittest` (lines 5, 7)
- `urllib` (lines 8, 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 14): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`
- `from export import test_library_html` (line 15): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/__init__.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `ROOT`

## Classes and functions

- **class `CrossReviewActionTests(unittest.TestCase)`** [L20-136]
- **method `CrossReviewActionTests.setUp`** [L21-26]: `def setUp(self)`
- **method `CrossReviewActionTests.folder`** [L31-32]: `def folder(self, job_id)`
- **method `CrossReviewActionTests.notebook_job`** [L34-42]: `def notebook_job(self)`
- **method `CrossReviewActionTests.edit`** [L44-48]: `def edit(self, job_id, fn)`
- **test `CrossReviewActionTests.test_success_pauses_persists_and_sends_nothing`** [L50-62]: `def test_success_pauses_persists_and_sends_nothing(self)`
- **test `CrossReviewActionTests.test_refusals_never_reach_the_pipeline`** [L64-83]: `def test_refusals_never_reach_the_pipeline(self)`
- **test `CrossReviewActionTests.test_pipeline_error_becomes_draft_error_and_job_unchanged`** [L85-91]: `def test_pipeline_error_becomes_draft_error_and_job_unchanged(self)`
- **test `CrossReviewActionTests.test_http_route_and_job_flag`** [L93-104]: `def test_http_route_and_job_flag(self)`
- **test `CrossReviewActionTests.test_ui_static_presence`** [L106-128]: `def test_ui_static_presence(self)`
- **test `CrossReviewActionTests.test_help_documents_names_and_cross_review`** [L130-136]: `def test_help_documents_names_and_cross_review(self)`

