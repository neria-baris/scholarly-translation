# `tests/ui/test_web_ui.py`

- Source: [tests/ui/test_web_ui.py](../../../../../tests/ui/test_web_ui.py)
- Kind: python
- Lines: 168

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 12, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 13, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 6)
- `json` (lines 1)
- `pathlib` (lines 7)
- `tempfile` (lines 2)
- `threading` (lines 3)
- `time` (lines 4)
- `unittest` (lines 5, 8)
- `urllib` (lines 9, 10)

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

- **class `BrowserShellTests(unittest.TestCase)`** [L16-42]
- **method `BrowserShellTests.setUp`** [L17-21]: `def setUp(self)`
- **method `BrowserShellTests.tearDown`** [L23-26]: `def tearDown(self)`
- **method `BrowserShellTests.post`** [L28-37]: `def post(self, route, payload, token='test-token')`
- **test `BrowserShellTests.test_a_wrong_token_is_refused`** [L39-42]: `def test_a_wrong_token_is_refused(self)`
- **class `DocumentFlowHTTPTests(unittest.TestCase)`** [L45-164]
- **method `DocumentFlowHTTPTests.setUp`** [L47-54]: `def setUp(self)`
- **method `DocumentFlowHTTPTests.tearDown`** [L56-59]: `def tearDown(self)`
- **test `DocumentFlowHTTPTests.test_document_lifecycle_download_and_optional_review`** [L61-91]: `def test_document_lifecycle_download_and_optional_review(self)`
- **test `DocumentFlowHTTPTests.test_document_guards_and_live_consent`** [L93-114]: `def test_document_guards_and_live_consent(self)`
- **test `DocumentFlowHTTPTests.test_model_list_is_populated_from_a_supplied_model_config_file_not_hard_coded`** [L116-142]: `def test_model_list_is_populated_from_a_supplied_model_config_file_not_hard_coded(self)`
- **test `DocumentFlowHTTPTests.test_every_answer_with_a_job_carries_what_the_page_shows`** [L144-154]: `def test_every_answer_with_a_job_carries_what_the_page_shows(self)`
- **test `DocumentFlowHTTPTests.test_an_upload_the_disk_refuses_gets_an_answer_and_leaves_nothing`** [L156-164]: `def test_an_upload_the_disk_refuses_gets_an_answer_and_leaves_nothing(self)`

