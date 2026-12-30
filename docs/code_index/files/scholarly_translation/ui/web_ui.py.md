# `scholarly_translation/ui/web_ui.py`

- Source: [scholarly_translation/ui/web_ui.py](../../../../../scholarly_translation/ui/web_ui.py)
- Kind: python
- Lines: 1394

## Module docstring

> The local browser interface. No runtime service beyond localhost.

## Imports

### Internal (repo files)

- `from ..models import settings` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 19, via relative)
- `from ..review import review_salvage` -> [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 20, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 21, via relative)
- `from ..translate import user_glossary` -> [scholarly_translation/translate/user_glossary.py](../translate/user_glossary.py.md) (line 22, via relative)
- `from ..models.settings import ModelSettingsError` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 23, via relative)
- `from .. import app_paths` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 24, via relative)
- `from ..account.google_auth import AccountConfigError, GoogleAccount, GoogleClientConfig, SignedOut, SignInError, default_google_store` -> [scholarly_translation/account/google_auth.py](../account/google_auth.py.md) (line 25, via relative)
- `from ..account.drive_library import DriveError, DriveLibrary, DriveNetworkError, DriveQuotaError, SyncConflict, validate_job_id` -> [scholarly_translation/account/drive_library.py](../account/drive_library.py.md) (line 28, via relative)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 41, via relative) (inside a function)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 48, via relative) (inside a function)
- `from ..account.openai_auth import default_openai_account` -> [scholarly_translation/account/openai_auth.py](../account/openai_auth.py.md) (line 69, via relative) (inside a function)
- `from ..models.chatgpt_plan import ChatGPTPlanAdapter, PlanFirstAdapter, PlanState` -> [scholarly_translation/models/chatgpt_plan.py](../models/chatgpt_plan.py.md) (line 78, via relative) (inside a function)
- `from ..translate.document_draft import DocumentDraftError, DocumentJobs, MAX_FILE_BYTES, render_download, validate_settings` -> [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 223, via relative) (inside a function)
- `from ..translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 226, via relative) (inside a function)
- `from ..export.common import list_pdf_fonts` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 227, via relative) (inside a function)
- `from ..models.adapter import build_translation_adapter` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 228, via relative) (inside a function)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 229, via relative) (inside a function)
- `from ..learning.service import LearningService` -> [scholarly_translation/learning/service.py](../learning/service.py.md) (line 259, via relative) (inside a function)
- `from ..comics.service import ComicJobs` -> [scholarly_translation/comics/service.py](../comics/service.py.md) (line 268, via relative) (inside a function)
- `from ..learning.contracts import require` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 329, via relative) (inside a function)
- `from ..learning.controls import learning_model_selection` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 330, via relative) (inside a function)
- `from ..comics.service import require` -> [scholarly_translation/comics/service.py](../comics/service.py.md) (line 349, via relative) (inside a function)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 352, via relative) (inside a function)
- `from ..learning.contracts import require` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 372, via relative) (inside a function)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 375, via relative) (inside a function)
- `from ..learning.importer import import_translation_job` -> [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 382, via relative) (inside a function)
- `from scholarly_translation.learning.catalog import WORDLIST_DIR` -> [scholarly_translation/learning/catalog.py](../learning/catalog.py.md) (line 840, via unique basename) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 880, via relative) (inside a function)
- `from ..comics.service import ComicServiceError` -> [scholarly_translation/comics/service.py](../comics/service.py.md) (line 933, via relative) (inside a function)
- `from ..comics.service import ComicServiceError` -> [scholarly_translation/comics/service.py](../comics/service.py.md) (line 946, via relative) (inside a function)
- `from ..learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 992, via relative) (inside a function)
- `from ..learning.importer import title_from_filename` -> [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 1003, via relative) (inside a function)
- `from ..learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 1068, via relative) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 1244, via relative) (inside a function)
- `from ..translate.book_notebook import render_markdown` -> [scholarly_translation/translate/book_notebook.py](../translate/book_notebook.py.md) (line 1311, via relative) (inside a function)
- `from ..translate.name_table import render_markdown` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 1312, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 1367, via relative) (inside a function)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 1378, via relative) (inside a function)

### External (third-party)

- `reportlab` (lines 1325)

### Standard library

- `__future__` (lines 3)
- `dataclasses` (lines 5)
- `html` (lines 6)
- `http` (lines 15)
- `json` (lines 7)
- `os` (lines 8)
- `pathlib` (lines 16)
- `re` (lines 9)
- `secrets` (lines 10)
- `shutil` (lines 11)
- `threading` (lines 12)
- `time` (lines 13)
- `urllib` (lines 17)
- `webbrowser` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scripts/design/serve_ui_sandbox.py](../../scripts/design/serve_ui_sandbox.py.md) (line 27, import)
- [tests/comics/test_comic_service.py](../../tests/comics/test_comic_service.py.md) (line 22, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 19, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 24, import)
- [tests/learning/test_learning_http.py](../../tests/learning/test_learning_http.py.md) (line 11, import)
- [tests/models/test_key_store.py](../../tests/models/test_key_store.py.md) (line 20, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 20, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 16, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 25, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 26, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 23, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 25, import)
- [tests/ui/test_openai_account_ui.py](../../tests/ui/test_openai_account_ui.py.md) (line 19, import)
- [tests/ui/test_openai_account_ui.py](../../tests/ui/test_openai_account_ui.py.md) (line 20, import)
- [tests/ui/test_profile_everywhere.py](../../tests/ui/test_profile_everywhere.py.md) (line 12, import)
- [tests/ui/test_single_instance.py](../../tests/ui/test_single_instance.py.md) (line 8, import)
- [tests/ui/test_ui_automation_contract.py](../../tests/ui/test_ui_automation_contract.py.md) (line 17, import)
- [tests/ui/test_ui_redesign.py](../../tests/ui/test_ui_redesign.py.md) (line 11, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 14, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 15, import)
- [tests/ui/test_web_ui.py](../../tests/ui/test_web_ui.py.md) (line 12, import)
- [tests/ui/test_web_ui.py](../../tests/ui/test_web_ui.py.md) (line 13, import)

## Top-level constants

- `MAX_LIBRARY_DOCUMENTS`
- `MAX_UPLOAD`
- `OUTPUT_ROOT`
- `PENDING_SIGN_IN_SECONDS`
- `ROOT`
- `UI_DIR`
- `_PROVIDER_ID_RE`
- `_SIGN_IN_PAGE`

## Classes and functions

- **function `ui_status`** [L38-44]: `def ui_status() -> dict | None` - Updater status for the UI; None in a development checkout or on any error.
- **function `set_auto_update`** [L47-49]: `def set_auto_update(enabled: bool) -> None`
- **function `_default_account`** [L52-62]: `def _default_account()` - The production Google account object, or None when the feature is unavailable
- **function `_default_openai_account`** [L65-72]: `def _default_openai_account()` - The production OpenAI account object, or None when the feature is unavailable
- **function `_plan_classes`** [L75-81]: `def _plan_classes()` - (PlanState, ChatGPTPlanAdapter, PlanFirstAdapter), or None when the plan module is unavailable.
- **function `_is_native_openai`** [L84-85]: `def _is_native_openai(definition) -> bool`
- **function `_sign_in_page`** [L97-108]: `def _sign_in_page(ok: bool, detail: str = '') -> bytes`
- **function `_drive_error`** [L111-123]: `def _drive_error(exc: Exception) -> tuple[int, dict]` - Map a Drive/sign-in failure to (status, safe JSON). Never includes raw detail.
- **function `_document_library`** [L132-178]: `def _document_library(document_jobs) -> list[dict]` - Completed document jobs, newest first, without source text or local
- **function `_document_in_progress`** [L181-218]: `def _document_in_progress(document_jobs) -> list[dict]` - Unfinished automation jobs with saved work, newest first: progress, spend
- **function `make_handler`** [L221-1339]: `def make_handler(token: str, model_config_path: str | None = None, *, learning_service=None, key_store=None, account_factory=None, drive_factory=None, openai_account_factory=None, plan_state=None)`
- **function `running_instance_url`** [L1342-1348]: `def running_instance_url(folder: Path) -> str | None` - The address the live server recorded, if it is a local UI address.
- **function `main`** [L1351-1390]: `def main() -> int`

