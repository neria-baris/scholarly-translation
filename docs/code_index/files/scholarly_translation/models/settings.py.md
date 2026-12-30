# `scholarly_translation/models/settings.py`

- Source: [scholarly_translation/models/settings.py](../../../../../scholarly_translation/models/settings.py)
- Kind: python
- Lines: 204

## Module docstring

> UI-facing model/QA settings: catalogue listing and a config-from-selections
> builder for the local document UI (AUTOMATION-3/4). This module never stores,
> logs or echoes a credential value; it only assigns a deterministic
> ``credential_env`` name used later purely as a label. The actual secret value
> lives only in ``web_ui.py``'s in-memory session store and is injected directly
> into ``model_adapter.build_translation_adapter`` by a per-job adapter_factory,
> never through ``os.environ``.

## Imports

### Internal (repo files)

- `from . import catalog` -> [scholarly_translation/models/catalog.py](catalog.py.md) (line 19, via relative)
- `from .config import ModelConfigError, ModelConfiguration` -> [scholarly_translation/models/config.py](config.py.md) (line 20, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 13)
- `hashlib` (lines 16)
- `re` (lines 17)
- `urllib` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 1568, import)
- [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 37, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 94, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 19, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 23, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 12, import)
- [tests/learning/test_learning_http.py](../../tests/learning/test_learning_http.py.md) (line 114, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 11, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 9, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 18, import)
- [tests/ui/test_automation_3.py](../../tests/ui/test_automation_3.py.md) (line 24, import)

## Top-level constants

- `ROLE_NAMES`
- `_CREDENTIAL_ENV`
- `_FORBIDDEN_FIELD_MARKERS`
- `_OTHER_PROVIDER_TYPES`

## Classes and functions

- **function `endpoint_provider_id`** [L24-26]: `def endpoint_provider_id(provider_type, base_url)`
- **class `ModelSettingsError(ValueError)`** [L35-36] - Malformed UI model/QA selection; messages never contain credential values.
- **function `catalogue`** [L39-56]: `def catalogue() -> list[dict]` - Dated, secret-free real-translator-model catalogue for the UI select,
- **function `_finite_nonneg`** [L59-60]: `def _finite_nonneg(value)`
- **function `_validate_other`** [L63-115]: `def _validate_other(data: dict) -> dict`
- **function `_reject_credential_fields`** [L121-126]: `def _reject_credential_fields(data: dict) -> None`
- **function `_resolve_role_selection`** [L129-176]: `def _resolve_role_selection(selection)`
- **function `build_configuration`** [L179-204]: `def build_configuration(role_selections) -> ModelConfiguration` - Build a full :class:`ModelConfiguration` from simple per-role UI

