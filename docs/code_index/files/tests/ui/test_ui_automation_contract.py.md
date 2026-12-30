# `tests/ui/test_ui_automation_contract.py`

- Source: [tests/ui/test_ui_automation_contract.py](../../../../../tests/ui/test_ui_automation_contract.py)
- Kind: python
- Lines: 216

## Module docstring

> Real HTTP-to-worker acceptance with injected providers; no external calls.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 17, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 18, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 10)
- `io` (lines 3)
- `json` (lines 2)
- `pathlib` (lines 11)
- `re` (lines 4)
- `tempfile` (lines 5)
- `threading` (lines 6)
- `time` (lines 7)
- `types` (lines 12)
- `unittest` (lines 8, 13)
- `urllib` (lines 14, 15)
- `zipfile` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 19): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `UIAutomationContractTests(unittest.TestCase)`** [L22-216]
- **method `UIAutomationContractTests.setUp`** [L23-50]: `def setUp(self)`
- **method `UIAutomationContractTests.stop`** [L52-56]: `def stop(self)`
- **method `UIAutomationContractTests.post`** [L58-62]: `def post(self, route, data, binary=False)`
- **method `UIAutomationContractTests.adapter`** [L64-80]: `def adapter(self, provider, model, **kwargs)`
- **method `UIAutomationContractTests.keys`** [L82-84]: `def keys(self, writer=None, qa=None)`
- **method `UIAutomationContractTests.wait_job`** [L86-93]: `def wait_job(self, job_id, states=('completed', 'failed', 'paused'))`
- **method `UIAutomationContractTests.start`** [L95-97]: `def start(self)`
- **test `UIAutomationContractTests.test_memory_keys_resolved_caps_accounting_and_font_download_zero_calls`** [L99-121]: `def test_memory_keys_resolved_caps_accounting_and_font_download_zero_calls(self)`
- **test `UIAutomationContractTests.test_pause_after_inflight_response_then_resume_with_new_qa_key_no_translation_resend`** [L123-140]: `def test_pause_after_inflight_response_then_resume_with_new_qa_key_no_translation_resend(self)`
- **test `UIAutomationContractTests.test_completed_resume_does_not_need_renewed_keys_or_call_provider`** [L142-150]: `def test_completed_resume_does_not_need_renewed_keys_or_call_provider(self)`
- **test `UIAutomationContractTests.test_malformed_quality_fails_as_http_error_before_generation`** [L152-159]: `def test_malformed_quality_fails_as_http_error_before_generation(self)`
- **test `UIAutomationContractTests.test_missing_quality_uses_validated_default_instead_of_crashing`** [L161-167]: `def test_missing_quality_uses_validated_default_instead_of_crashing(self)`
- **test `UIAutomationContractTests.test_wrong_origin_blocks_key_save`** [L169-176]: `def test_wrong_origin_blocks_key_save(self)`
- **test `UIAutomationContractTests.test_credential_as_provider_id_is_refused_without_echo`** [L178-183]: `def test_credential_as_provider_id_is_refused_without_echo(self)`
- **test `UIAutomationContractTests.test_help_prices_preserve_fractional_write_rate_and_html`** [L185-191]: `def test_help_prices_preserve_fractional_write_rate_and_html(self)`
- **test `UIAutomationContractTests.test_literary_epub_automated_qa_upload_export_and_completed_resume`** [L193-216]: `def test_literary_epub_automated_qa_upload_export_and_completed_resume(self)`

