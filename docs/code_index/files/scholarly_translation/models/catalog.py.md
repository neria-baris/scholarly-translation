# `scholarly_translation/models/catalog.py`

- Source: [scholarly_translation/models/catalog.py](../../../../../scholarly_translation/models/catalog.py)
- Kind: python
- Lines: 223

## Module docstring

> Secret-free model catalogue: dated list pricing and context/output limits.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 20)
- `dataclasses` (lines 23)
- `math` (lines 22)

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
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 601, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 686, import)
- [scholarly_translation/models/adapter.py](adapter.py.md) (line 18, import)
- [scholarly_translation/models/chatgpt_plan.py](chatgpt_plan.py.md) (line 16, import)
- [scholarly_translation/models/config.py](config.py.md) (line 15, import)
- [scholarly_translation/models/settings.py](settings.py.md) (line 19, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 166, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 34, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 524, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 1514, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 901, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 946, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1277, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 18, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 92, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 203, import)
- [tests/models/test_model_config.py](../../tests/models/test_model_config.py.md) (line 272, import)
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

- **class `ModelCatalogError(ValueError)`** [L43-44] - Malformed custom pricing or usage; never a network or credential error.
- **class `ModelPricing`** [L48-58] decorators: @dataclass(frozen=True)
- **function `default_reasoning`** [L101-105]: `def default_reasoning(entry)` - The default effort of a catalogue entry: its explicit default, else its first listed value, else None.
- **function `known_models`** [L108-110]: `def known_models(provider=None)` - Sorted model identifiers in the catalogue, optionally filtered by provider.
- **function `resolve`** [L113-115]: `def resolve(provider, model)` - The catalogued ``ModelPricing`` for (provider, model), or ``None`` if unknown.
- **function `_finite_nonnegative`** [L118-119]: `def _finite_nonnegative(value)`
- **function `validate_custom_pricing`** [L122-144]: `def validate_custom_pricing(rates)` - Validate an explicit custom-rate mapping.
- **function `unknown_model_pricing`** [L147-151]: `def unknown_model_pricing()` - Explicit conservative assumption for a model with no catalogue entry and
- **function `_valid_usage`** [L154-163]: `def _valid_usage(value)`
- **function `estimate_cost`** [L166-223]: `def estimate_cost(provider, model, token_usage, *, custom_rates=None)` - List-price cost estimate from already-observed usage.

