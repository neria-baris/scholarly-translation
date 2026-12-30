# `tests/export/test_library_html.py`

- Source: [tests/export/test_library_html.py](../../../../../tests/export/test_library_html.py)
- Kind: python
- Lines: 305

## Module docstring

> LIBRARY-HTML-INSTALLER B1: HTML export, html render_download, the
> /document-library route and the /document-download ``format`` field.
> Offline only: auto (mock) model, no provider calls.

## Imports

### Internal (repo files)

- `from scholarly_translation.export import common` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 18, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 19, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentDraftError, DocumentJobs, render_download` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 20, via unique basename)
- `from scholarly_translation.export.common import ExportError, ordered_render_units` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 21, via unique basename)
- `from scholarly_translation.export.html import export_html` -> [scholarly_translation/export/html.py](../../scholarly_translation/export/html.py.md) (line 22, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 23, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 24, via unique basename)

### External (third-party)

- none

### Standard library

- `base64` (lines 4)
- `http` (lines 11)
- `json` (lines 5)
- `pathlib` (lines 12)
- `re` (lines 6)
- `tempfile` (lines 7)
- `threading` (lines 8)
- `time` (lines 9)
- `unittest` (lines 10, 13)
- `urllib` (lines 14, 15, 16)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from translate.test_document_draft import make_simple_pdf` (line 26): `scholarly_translation/translate/__init__.py`, `tests/translate/test_document_draft.py`
- `from export.test_export_epub import make_epub` (line 27): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`
- `from export.test_export_pdf import _build_structure_from_lines` (line 28): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_pdf.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `_RUNNING`

## Classes and functions

- **function `_wait`** [L33-40]: `def _wait(jobs, job_id)`
- **function `_body_blocks`** [L43-46]: `def _body_blocks(page)`
- **class `ExportHtmlTests(unittest.TestCase)`** [L49-124]
- **method `ExportHtmlTests.setUp`** [L50-57]: `def setUp(self)`
- **method `ExportHtmlTests.tearDown`** [L59-60]: `def tearDown(self)`
- **test `ExportHtmlTests.test_self_contained_rtl_escaped_document`** [L62-77]: `def test_self_contained_rtl_escaped_document(self)`
- **test `ExportHtmlTests.test_unit_order_and_kinds_match_pdf_export`** [L79-92]: `def test_unit_order_and_kinds_match_pdf_export(self)`
- **test `ExportHtmlTests.test_untranslated_units_fall_back_to_source_text`** [L94-100]: `def test_untranslated_units_fall_back_to_source_text(self)`
- **test `ExportHtmlTests.test_malformed_translations_and_structure_raise_export_error`** [L102-106]: `def test_malformed_translations_and_structure_raise_export_error(self)`
- **test `ExportHtmlTests.test_font_embedding_and_validation`** [L108-124]: `def test_font_embedding_and_validation(self)`
- **class `RenderDownloadHtmlTests(unittest.TestCase)`** [L127-159]
- **method `RenderDownloadHtmlTests.setUp`** [L128-130]: `def setUp(self)`
- **method `RenderDownloadHtmlTests.tearDown`** [L132-133]: `def tearDown(self)`
- **test `RenderDownloadHtmlTests.test_html_for_completed_pdf_and_epub_jobs`** [L135-159]: `def test_html_for_completed_pdf_and_epub_jobs(self)`
- **class `LibraryHttpTests(unittest.TestCase)`** [L162-301]
- **method `LibraryHttpTests.setUp`** [L163-173]: `def setUp(self)`
- **method `LibraryHttpTests.tearDown`** [L175-180]: `def tearDown(self)`
- **method `LibraryHttpTests.request`** [L182-185]: `def request(self, route, payload, token='test-token')`
- **method `LibraryHttpTests.post`** [L187-189]: `def post(self, route, payload, token='test-token')`
- **method `LibraryHttpTests._complete_job`** [L191-208]: `def _complete_job(self, name, make, settings=None)`
- **test `LibraryHttpTests.test_library_lists_completed_jobs_only_and_skips_corrupt`** [L210-247]: `def test_library_lists_completed_jobs_only_and_skips_corrupt(self)`
- **test `LibraryHttpTests.test_library_caps_at_200`** [L249-260]: `def test_library_caps_at_200(self)`
- **test `LibraryHttpTests.test_download_format_html_pdf_and_rejections`** [L262-287]: `def test_download_format_html_pdf_and_rejections(self)`
- **test `LibraryHttpTests.test_epub_job_html_download_accepts_font`** [L289-301]: `def test_epub_job_html_download_accepts_font(self)`

