# `scholarly_translation/models/config.py`

- Source: [scholarly_translation/models/config.py](../../../../../scholarly_translation/models/config.py)
- Kind: python
- Lines: 244

## Module docstring

> Versioned, secret-free provider/model configuration.

## Imports

### Internal (repo files)

- `from .catalog import ModelCatalogError, validate_custom_pricing` -> [scholarly_translation/models/catalog.py](catalog.py.md) (line 15, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `dataclasses` (lines 11)
- `json` (lines 8)
- `os` (lines 9)
- `pathlib` (lines 12)
- `re` (lines 10)
- `urllib` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 630, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 762, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 41, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 466, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 509, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 760, import)
- [scholarly_translation/models/adapter.py](adapter.py.md) (line 19, import)
- [scholarly_translation/models/settings.py](settings.py.md) (line 20, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 35, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 17, import)
- [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 33, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 29, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 57, import)
- [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 16, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 33, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 225, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 14, import)
- [tests/_long_docs_synth.py](../../tests/_long_docs_synth.py.md) (line 6, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 18, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 22, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 23, import)
- [tests/models/test_reasoning_choice.py](../../tests/models/test_reasoning_choice.py.md) (line 17, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 22, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 16, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 14, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 27, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 24, import)
- [tests/translate/test_chapter_pipeline.py](../../tests/translate/test_chapter_pipeline.py.md) (line 17, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 20, import)
- [tests/translate/test_job_blocks.py](../../tests/translate/test_job_blocks.py.md) (line 13, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 23, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 16, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 17, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 20, import)
- [tests/ui/test_automation_1.py](../../tests/ui/test_automation_1.py.md) (line 23, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 9, import)
- [tests/ui/test_automation_2_contract.py](../../tests/ui/test_automation_2_contract.py.md) (line 10, import)

## Top-level constants

- `PROVIDER_TYPES`
- `ROLES`
- `_ENV_NAME`
- `_REASONING`

## Classes and functions

- **class `ModelConfigError(ValueError)`** [L30-31] - Malformed model configuration; messages never contain credential values.
- **function `_object`** [L34-37]: `def _object(value, name)`
- **function `_keys`** [L40-43]: `def _keys(value, allowed, name)`
- **function `_positive_int`** [L46-51]: `def _positive_int(value, name, *, optional=False)`
- **class `ModelCapabilities`** [L55-112] decorators: @dataclass(frozen=True)
- **method `ModelCapabilities.from_dict`** [L73-100]: `def from_dict(data)` decorators: @staticmethod
- **method `ModelCapabilities.to_dict`** [L102-112]: `def to_dict(self)`
- **class `ProviderDefinition`** [L116-170] decorators: @dataclass(frozen=True)
- **method `ProviderDefinition.from_dict`** [L123-151]: `def from_dict(provider_id, data)` decorators: @staticmethod
- **method `ProviderDefinition.require_credential`** [L153-162]: `def require_credential(self, environ=None)`
- **method `ProviderDefinition.to_dict`** [L164-170]: `def to_dict(self)`
- **class `ModelSelection`** [L174-196] decorators: @dataclass(frozen=True)
- **method `ModelSelection.from_dict`** [L181-192]: `def from_dict(role, data)` decorators: @staticmethod
- **method `ModelSelection.to_dict`** [L194-196]: `def to_dict(self)`
- **class `ModelConfiguration`** [L200-235] decorators: @dataclass(frozen=True)
- **method `ModelConfiguration.from_dict`** [L206-222]: `def from_dict(data)` decorators: @staticmethod
- **method `ModelConfiguration.resolve`** [L224-230]: `def resolve(self, role)`
- **method `ModelConfiguration.to_dict`** [L232-235]: `def to_dict(self)`
- **function `load_model_configuration`** [L238-244]: `def load_model_configuration(path)`

