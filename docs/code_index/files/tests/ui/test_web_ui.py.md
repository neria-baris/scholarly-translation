# `tests/ui/test_web_ui.py`

- Source: [tests/ui/test_web_ui.py](../../../../../tests/ui/test_web_ui.py)
- Kind: python
- Lines: 208

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.ui.gui import STEPS, build_command` -> [scholarly_translation/ui/gui.py](../../scholarly_translation/ui/gui.py.md) (line 13, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 14, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 15, via unique basename)

### External (third-party)

- none

### Standard library

- `hashlib` (lines 2)
- `http` (lines 7)
- `json` (lines 1)
- `pathlib` (lines 8)
- `tempfile` (lines 3)
- `threading` (lines 4)
- `time` (lines 5)
- `unittest` (lines 6, 9)
- `urllib` (lines 10, 11)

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

- **class `BrowserShellTests(unittest.TestCase)`** [L18-91]
- **method `BrowserShellTests.setUp`** [L19-23]: `def setUp(self)`
- **method `BrowserShellTests.tearDown`** [L25-28]: `def tearDown(self)`
- **method `BrowserShellTests.post`** [L30-39]: `def post(self, route, payload, token='test-token')`
- **test `BrowserShellTests.test_mock_demo_runs_through_browser_endpoint`** [L41-51]: `def test_mock_demo_runs_through_browser_endpoint(self)`
- **test `BrowserShellTests.test_paid_request_needs_explicit_confirmation`** [L53-57]: `def test_paid_request_needs_explicit_confirmation(self)`
- **test `BrowserShellTests.test_token_and_required_fields`** [L59-65]: `def test_token_and_required_fields(self)`
- **test `BrowserShellTests.test_session_key_is_never_echoed`** [L67-72]: `def test_session_key_is_never_echoed(self)`
- **test `BrowserShellTests.test_preview_pairs_only_matching_source_and_draft`** [L74-91]: `def test_preview_pairs_only_matching_source_and_draft(self)`
- **class `DocumentFlowHTTPTests(unittest.TestCase)`** [L94-204]
- **method `DocumentFlowHTTPTests.setUp`** [L96-103]: `def setUp(self)`
- **method `DocumentFlowHTTPTests.tearDown`** [L105-108]: `def tearDown(self)`
- **test `DocumentFlowHTTPTests.test_document_lifecycle_download_and_optional_review`** [L110-140]: `def test_document_lifecycle_download_and_optional_review(self)`
- **test `DocumentFlowHTTPTests.test_document_guards_and_live_consent`** [L142-163]: `def test_document_guards_and_live_consent(self)`
- **test `DocumentFlowHTTPTests.test_model_list_is_populated_from_a_supplied_model_config_file_not_hard_coded`** [L165-194]: `def test_model_list_is_populated_from_a_supplied_model_config_file_not_hard_coded(self)`
- **test `DocumentFlowHTTPTests.test_advanced_dashboard_unaffected_by_simple_flow_changes`** [L196-204]: `def test_advanced_dashboard_unaffected_by_simple_flow_changes(self)`

