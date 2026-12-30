# `scholarly_translation/models/provider.py`

- Source: [scholarly_translation/models/provider.py](../../../../../scholarly_translation/models/provider.py)
- Kind: python
- Lines: 101

## Module docstring

> Translation provider configuration and swappable adapter interface.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `dataclasses` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 12, import)
- [tests/core/test_skeleton.py](../../tests/core/test_skeleton.py.md) (line 13, import)

## Top-level constants

- `ALLOWED_CONFIG_FIELDS`
- `MOCK_PLACEHOLDER_PREFIX`
- `SUPPORTED_MODELS`
- `SUPPORTED_PROVIDERS`

## Classes and functions

- **class `UnsupportedProviderError(ValueError)`** [L17-18]
- **class `ConfigValidationError(ValueError)`** [L21-26] - Raised for malformed or disallowed provider config input.
- **class `ProviderConfig`** [L30-81] decorators: @dataclass(frozen=True)
- **method `ProviderConfig.__post_init__`** [L35-47]: `def __post_init__(self) -> None`
- **method `ProviderConfig.to_dict`** [L49-54]: `def to_dict(self) -> dict`
- **method `ProviderConfig.from_dict`** [L57-81]: `def from_dict(data: dict) -> 'ProviderConfig'` decorators: @staticmethod - Strictly validate a config mapping before building a config.
- **class `TranslationAdapter`** [L84-88] - Small adapter contract. A store never depends on a specific adapter.
- **method `TranslationAdapter.translate`** [L87-88]: `def translate(self, text: str, target_language: str) -> str`
- **class `MockTranslationAdapter(TranslationAdapter)`** [L91-95] - No external calls. Output is explicitly marked as a placeholder.
- **method `MockTranslationAdapter.translate`** [L94-95]: `def translate(self, text: str, target_language: str) -> str`
- **function `build_adapter`** [L98-101]: `def build_adapter(config: ProviderConfig) -> TranslationAdapter`

