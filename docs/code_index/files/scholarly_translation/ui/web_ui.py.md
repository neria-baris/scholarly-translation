# `scholarly_translation/ui/web_ui.py`

- Source: [scholarly_translation/ui/web_ui.py](../../../../../scholarly_translation/ui/web_ui.py)
- Kind: python
- Lines: 1519

## Module docstring

> Local browser shell over the existing CLI. No runtime service beyond localhost.

## Imports

### Internal (repo files)

- `from .gui import STEPS, build_command` -> [scholarly_translation/ui/gui.py](gui.py.md) (line 22, via relative)
- `from .ui_decisions import UIDecisionError, glossary_action, glossary_options, source_decisions, source_options` -> [scholarly_translation/ui/ui_decisions.py](ui_decisions.py.md) (line 23, via relative)
- `from ..models import settings` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 26, via relative)
- `from ..review import review_salvage` -> [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 27, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 28, via relative)
- `from ..translate import user_glossary` -> [scholarly_translation/translate/user_glossary.py](../translate/user_glossary.py.md) (line 29, via relative)
- `from ..models.settings import ModelSettingsError` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 30, via relative)
- `from .. import app_paths` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 31, via relative)
- `from ..account.google_auth import AccountConfigError, GoogleAccount, GoogleClientConfig, SignedOut, SignInError, default_google_store` -> [scholarly_translation/account/google_auth.py](../account/google_auth.py.md) (line 32, via relative)
- `from ..account.drive_library import DriveError, DriveLibrary, DriveNetworkError, DriveQuotaError, SyncConflict, validate_job_id` -> [scholarly_translation/account/drive_library.py](../account/drive_library.py.md) (line 35, via relative)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 53, via relative) (inside a function)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 60, via relative) (inside a function)
- `from ..account.openai_auth import default_openai_account` -> [scholarly_translation/account/openai_auth.py](../account/openai_auth.py.md) (line 81, via relative) (inside a function)
- `from ..models.chatgpt_plan import ChatGPTPlanAdapter, PlanFirstAdapter, PlanState` -> [scholarly_translation/models/chatgpt_plan.py](../models/chatgpt_plan.py.md) (line 90, via relative) (inside a function)
- `from ..translate.document_draft import DocumentDraftError, DocumentJobs, MAX_FILE_BYTES, MODEL_CHOICES, QUALITY_MODES, render_download, validate_settings` -> [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 327, via relative) (inside a function)
- `from ..translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 330, via relative) (inside a function)
- `from ..export.common import list_pdf_fonts` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 331, via relative) (inside a function)
- `from ..models.adapter import build_translation_adapter` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 332, via relative) (inside a function)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 333, via relative) (inside a function)
- `from ..translate.translation_profiles import SUPPORTED_PROFILE_IDS` -> [scholarly_translation/translate/translation_profiles.py](../translate/translation_profiles.py.md) (line 334, via relative) (inside a function)
- `from ..learning.service import LearningService` -> [scholarly_translation/learning/service.py](../learning/service.py.md) (line 366, via relative) (inside a function)
- `from ..learning.contracts import require` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 427, via relative) (inside a function)
- `from ..learning.controls import learning_model_selection` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 428, via relative) (inside a function)
- `from ..learning.contracts import require` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 436, via relative) (inside a function)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 439, via relative) (inside a function)
- `from ..learning.importer import import_translation_job` -> [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 454, via relative) (inside a function)
- `from scholarly_translation.learning.catalog import WORDLIST_DIR` -> [scholarly_translation/learning/catalog.py](../learning/catalog.py.md) (line 913, via unique basename) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 946, via relative) (inside a function)
- `from ..learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 1010, via relative) (inside a function)
- `from ..learning.importer import title_from_filename` -> [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 1021, via relative) (inside a function)
- `from ..learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../learning/contracts.py.md) (line 1072, via relative) (inside a function)
- `from ..models.catalog import CATALOG_VERSION` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 1265, via relative) (inside a function)
- `from ..translate.book_notebook import render_markdown` -> [scholarly_translation/translate/book_notebook.py](../translate/book_notebook.py.md) (line 1332, via relative) (inside a function)
- `from ..translate.name_table import render_markdown` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 1333, via relative) (inside a function)
- `from ..translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 1425, via relative) (inside a function)
- `from ..translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 1431, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 1492, via relative) (inside a function)
- `from ..update import updater` -> [scholarly_translation/update/updater.py](../update/updater.py.md) (line 1503, via relative) (inside a function)

### External (third-party)

- `reportlab` (lines 1346)

### Standard library

- `__future__` (lines 3)
- `dataclasses` (lines 5)
- `hashlib` (lines 6)
- `html` (lines 7)
- `http` (lines 17)
- `json` (lines 8)
- `os` (lines 9)
- `pathlib` (lines 18)
- `re` (lines 10)
- `secrets` (lines 11)
- `subprocess` (lines 12)
- `sys` (lines 13)
- `threading` (lines 14)
- `time` (lines 15)
- `urllib` (lines 19, 20)
- `webbrowser` (lines 16)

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
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 19, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 24, import)
- [tests/learning/test_learning_http.py](../../tests/learning/test_learning_http.py.md) (line 11, import)
- [tests/models/test_key_store.py](../../tests/models/test_key_store.py.md) (line 20, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 20, import)
- [tests/translate/test_user_terms.py](../../tests/translate/test_user_terms.py.md) (line 16, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 26, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 27, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 23, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 25, import)
- [tests/ui/test_openai_account_ui.py](../../tests/ui/test_openai_account_ui.py.md) (line 19, import)
- [tests/ui/test_openai_account_ui.py](../../tests/ui/test_openai_account_ui.py.md) (line 20, import)
- [tests/ui/test_profile_everywhere.py](../../tests/ui/test_profile_everywhere.py.md) (line 12, import)
- [tests/ui/test_single_instance.py](../../tests/ui/test_single_instance.py.md) (line 8, import)
- [tests/ui/test_ui_automation_contract.py](../../tests/ui/test_ui_automation_contract.py.md) (line 17, import)
- [tests/ui/test_ui_decisions.py](../../tests/ui/test_ui_decisions.py.md) (line 18, import)
- [tests/ui/test_ui_redesign.py](../../tests/ui/test_ui_redesign.py.md) (line 10, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 14, import)
- [tests/ui/test_update_ui.py](../../tests/ui/test_update_ui.py.md) (line 15, import)
- [tests/ui/test_web_ui.py](../../tests/ui/test_web_ui.py.md) (line 14, import)
- [tests/ui/test_web_ui.py](../../tests/ui/test_web_ui.py.md) (line 15, import)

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

- **function `_under_outputs`** [L45-47]: `def _under_outputs(candidate: Path) -> bool` - True when the path is inside a dev checkout's outputs/ or the data root.
- **function `ui_status`** [L50-56]: `def ui_status() -> dict | None` - Updater status for the UI; None in a development checkout or on any error.
- **function `set_auto_update`** [L59-61]: `def set_auto_update(enabled: bool) -> None`
- **function `_default_account`** [L64-74]: `def _default_account()` - The production Google account object, or None when the feature is unavailable
- **function `_default_openai_account`** [L77-84]: `def _default_openai_account()` - The production OpenAI account object, or None when the feature is unavailable
- **function `_plan_classes`** [L87-93]: `def _plan_classes()` - (PlanState, ChatGPTPlanAdapter, PlanFirstAdapter), or None when the plan module is unavailable.
- **function `_is_native_openai`** [L96-97]: `def _is_native_openai(definition) -> bool`
- **function `_sign_in_page`** [L109-120]: `def _sign_in_page(ok: bool, detail: str = '') -> bytes`
- **function `_drive_error`** [L123-135]: `def _drive_error(exc: Exception) -> tuple[int, dict]` - Map a Drive/sign-in failure to (status, safe JSON). Never includes raw detail.
- **function `public_steps`** [L141-146]: `def public_steps() -> list[dict]`
- **function `_read_artifact`** [L149-163]: `def _read_artifact(path: str, expected: str) -> dict | None`
- **function `_title`** [L166-170]: `def _title(uri: str) -> str`
- **function `preview_artifacts`** [L173-219]: `def preview_artifacts(paths: dict) -> dict`
- **function `local_library`** [L222-234]: `def local_library() -> list[dict]`
- **function `_document_library`** [L240-286]: `def _document_library(document_jobs) -> list[dict]` - Completed document jobs, newest first, without source text or local
- **function `_document_in_progress`** [L289-322]: `def _document_in_progress(document_jobs) -> list[dict]` - Unfinished automation jobs with saved work, newest first: progress, spend
- **function `make_handler`** [L325-1464]: `def make_handler(token: str, model_config_path: str | None = None, *, learning_service=None, key_store=None, account_factory=None, drive_factory=None, openai_account_factory=None, plan_state=None)`
- **function `running_instance_url`** [L1467-1473]: `def running_instance_url(folder: Path) -> str | None` - The address the live server recorded, if it is a local UI address.
- **function `main`** [L1476-1515]: `def main() -> int`

