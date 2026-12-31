# `scholarly_translation/models/catalog.py`

- Source: [scholarly_translation/models/catalog.py](../../../../../scholarly_translation/models/catalog.py)
- Kind: python
- Lines: 268

## Module docstring

> Secret-free model catalogue: dated list pricing and context/output limits.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 26)
- `dataclasses` (lines 29)
- `math` (lines 28)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 6, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 600, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 662, import)
- [scholarly_translation/models/adapter.py](adapter.py.md) (line 15, import)
- [scholarly_translation/models/chatgpt_plan.py](chatgpt_plan.py.md) (line 16, import)
- [scholarly_translation/models/config.py](config.py.md) (line 15, import)
- [scholarly_translation/models/settings.py](settings.py.md) (line 19, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 146, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 36, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 657, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 56, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 1194, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 691, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 881, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1245, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 18, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 92, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 205, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 19, import)
- [tests/ui/test_account_sync.py](../../tests/ui/test_account_sync.py.md) (line 52, import)
- [tests/ui/test_account_sync.py](../../tests/ui/test_account_sync.py.md) (line 58, import)
- [tests/ui/test_automation_1.py](../../tests/ui/test_automation_1.py.md) (line 14, import)
- [tests/ui/test_keys_guide.py](../../tests/ui/test_keys_guide.py.md) (line 55, import)

## Top-level constants

- `CATALOG_VERSION`
- `LONG_CONTEXT_INPUT_MULTIPLIER`
- `LONG_CONTEXT_INPUT_TOKENS`
- `LONG_CONTEXT_OUTPUT_MULTIPLIER`
- `UNKNOWN_MODEL_RATES`
- `_CATALOG`
- `_PRICING_FIELDS`
- `_USAGE_FIELDS`

## Classes and functions

- **class `ModelCatalogError(ValueError)`** [L49-50] - Malformed custom pricing or usage; never a network or credential error.
- **class `ModelPricing`** [L54-67] decorators: @dataclass(frozen=True)
- **function `default_reasoning`** [L152-156]: `def default_reasoning(entry)` - The default effort of a catalogue entry: its explicit default, else its first listed value, else None.
- **function `resolve`** [L159-161]: `def resolve(provider, model)` - The catalogued ``ModelPricing`` for (provider, model), or ``None`` if unknown.
- **function `_finite_nonnegative`** [L164-165]: `def _finite_nonnegative(value)`
- **function `validate_custom_pricing`** [L168-190]: `def validate_custom_pricing(rates)` - Validate an explicit custom-rate mapping.
- **function `unknown_model_pricing`** [L193-197]: `def unknown_model_pricing()` - Explicit conservative assumption for a model with no catalogue entry and
- **function `_valid_usage`** [L200-209]: `def _valid_usage(value)`
- **function `estimate_cost`** [L212-268]: `def estimate_cost(provider, model, token_usage, *, custom_rates=None)` - List-price cost estimate from already-observed usage.

