# `tests/ui/test_automation_3.py`

- Source: [tests/ui/test_automation_3.py](../../../../../tests/ui/test_automation_3.py)
- Kind: python
- Lines: 313

## Module docstring

> Focused HTTP/injected-client tests for the AUTOMATION-3/4 UI slice:
> mixed-role model/QA selection, custom/"other"-model estimates, malformed
> limits/rates/URLs, missing-credential preflight (zero generation), no
> secret ever reaching an artifact/response/config/environment, preview cost
> varying by selected model and including QA, the actual pause/resume route,
> and demo export. No network or paid provider call is made anywhere here.

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 21, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 23, via unique basename)
- `from scholarly_translation.models import settings` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 24, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 25, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 15)
- `json` (lines 8)
- `os` (lines 9)
- `pathlib` (lines 16)
- `re` (lines 10)
- `tempfile` (lines 11)
- `threading` (lines 12)
- `time` (lines 13)
- `types` (lines 20)
- `unittest` (lines 14, 19)
- `urllib` (lines 17, 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- `__import__` line 44: `unittest.mock`

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `MOCK_CONFIG`

## Classes and functions

- **class `Automation3HTTPTests(unittest.TestCase)`** [L39-309]
- **method `Automation3HTTPTests.setUp`** [L40-67]: `def setUp(self)`
- **method `Automation3HTTPTests.tearDown`** [L69-76]: `def tearDown(self)`
- **method `Automation3HTTPTests.post`** [L78-87]: `def post(self, route, payload, token='test-token', raw=False)`
- **method `Automation3HTTPTests.upload_sample`** [L89-94]: `def upload_sample(self)`
- **test `Automation3HTTPTests.test_new_routes_require_token`** [L97-102]: `def test_new_routes_require_token(self)`
- **test `Automation3HTTPTests.test_other_limits_use_full_window_and_reject_unsupported_output`** [L104-117]: `def test_other_limits_use_full_window_and_reject_unsupported_output(self)`
- **test `Automation3HTTPTests.test_endpoint_changes_require_distinct_memory_keys`** [L119-130]: `def test_endpoint_changes_require_distinct_memory_keys(self)`
- **test `Automation3HTTPTests.test_custom_endpoint_cannot_borrow_native_saved_key`** [L132-137]: `def test_custom_endpoint_cannot_borrow_native_saved_key(self)`
- **test `Automation3HTTPTests.test_unknown_config_field_errors_do_not_echo_submitted_secret`** [L139-144]: `def test_unknown_config_field_errors_do_not_echo_submitted_secret(self)`
- **test `Automation3HTTPTests.test_key_is_never_echoed_or_put_in_environ`** [L147-158]: `def test_key_is_never_echoed_or_put_in_environ(self)`
- **test `Automation3HTTPTests.test_preview_varies_by_selected_model_and_includes_qa`** [L161-194]: `def test_preview_varies_by_selected_model_and_includes_qa(self)`
- **test `Automation3HTTPTests.test_malformed_other_model_settings_are_rejected`** [L197-216]: `def test_malformed_other_model_settings_are_rejected(self)`
- **test `Automation3HTTPTests.test_missing_key_preflight_blocks_start_with_zero_generation`** [L219-233]: `def test_missing_key_preflight_blocks_start_with_zero_generation(self)`
- **test `Automation3HTTPTests.test_pause_and_resume_call_the_real_document_jobs_api`** [L236-279]: `def test_pause_and_resume_call_the_real_document_jobs_api(self)`
- **test `Automation3HTTPTests.test_demo_download_unaffected`** [L282-297]: `def test_demo_download_unaffected(self)`
- **test `Automation3HTTPTests.test_build_configuration_defaults_qa_to_translator_until_changed`** [L300-305]: `def test_build_configuration_defaults_qa_to_translator_until_changed(self)`
- **test `Automation3HTTPTests.test_build_configuration_rejects_missing_translator`** [L307-309]: `def test_build_configuration_rejects_missing_translator(self)`

