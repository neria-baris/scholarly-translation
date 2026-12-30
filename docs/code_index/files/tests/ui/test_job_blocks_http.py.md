# `tests/ui/test_job_blocks_http.py`

- Source: [tests/ui/test_job_blocks_http.py](../../../../../tests/ui/test_job_blocks_http.py)
- Kind: python
- Lines: 139

## Module docstring

> BLOCK-DECISIONS over HTTP: in-progress listing, partial download and decide.
> Offline only: the job is produced by the auto (mock) model, the failed call by a fake adapter.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook, chapter_pipeline, name_table` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md), [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md), [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.adapter import CacheablePrompt, TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 11, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 12, via unique basename)
- `from scholarly_translation.core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 121, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `json` (lines 3)
- `pathlib` (lines 5)
- `types` (lines 6)
- `unittest` (lines 4)
- `urllib` (lines 7, 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 15): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`
- `from export import test_library_html` (line 16): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/__init__.py`
- `from translate.test_pipeline_recovery_contract import configuration` (line 17): `scholarly_translation/translate/__init__.py`, `tests/translate/test_pipeline_recovery_contract.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `InProgressHttpTests(unittest.TestCase)`** [L20-135]
- **method `InProgressHttpTests.stuck_job`** [L25-43]: `def stuck_job(self)`
- **method `InProgressHttpTests.download`** [L45-47]: `def download(self, payload)`
- **test `InProgressHttpTests.test_name_is_corrected_inside_the_book`** [L49-70]: `def test_name_is_corrected_inside_the_book(self)`
- **test `InProgressHttpTests.test_in_progress_listing_partial_download_and_decision`** [L72-103]: `def test_in_progress_listing_partial_download_and_decision(self)`
- **test `InProgressHttpTests.test_delete_requires_confirmation_and_removes_the_job_folder`** [L106-118]: `def test_delete_requires_confirmation_and_removes_the_job_folder(self)`
- **test `InProgressHttpTests.test_running_job_cannot_be_deleted`** [L120-127]: `def test_running_job_cannot_be_deleted(self)`
- **test `InProgressHttpTests.test_help_documents_library_blocks_and_notebook`** [L129-135]: `def test_help_documents_library_blocks_and_notebook(self)`

