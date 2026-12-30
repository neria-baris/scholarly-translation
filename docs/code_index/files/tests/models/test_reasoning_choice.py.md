# `tests/models/test_reasoning_choice.py`

- Source: [tests/models/test_reasoning_choice.py](../../../../../tests/models/test_reasoning_choice.py)
- Kind: python
- Lines: 132

## Module docstring

> REASONING-CHOICE: a per-role reasoning effort chosen in the UI reaches the
> provider request; an unset level leaves configurations and identities as before.

## Imports

### Internal (repo files)

- `from scholarly_translation.models import settings` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 9, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 10, via unique basename)
- `from scholarly_translation.models.adapter import OpenAITextGenerationAdapter, RequestValidationError, TextGenerationResult, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 11, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities, ModelConfigError, ProviderDefinition` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 17, via unique basename)
- `from scholarly_translation.models.settings import ModelSettingsError` -> [scholarly_translation/models/settings.py](../../scholarly_translation/models/settings.py.md) (line 18, via unique basename)
- `from scholarly_translation.core.work_journal import fingerprint` -> [scholarly_translation/core/work_journal.py](../../scholarly_translation/core/work_journal.py.md) (line 19, via unique basename)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 5)
- `re` (lines 3)
- `types` (lines 6)
- `unittest` (lines 4, 7)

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

- `LUNA`
- `PACKAGE`
- `SOL`
- `SONNET`

## Classes and functions

- **class `CapabilitiesTests(unittest.TestCase)`** [L27-41]
- **test `CapabilitiesTests.test_reasoning_round_trips_and_is_omitted_when_unset`** [L28-35]: `def test_reasoning_round_trips_and_is_omitted_when_unset(self)`
- **test `CapabilitiesTests.test_malformed_reasoning_is_rejected`** [L37-41]: `def test_malformed_reasoning_is_rejected(self)`
- **class `SelectionTests(unittest.TestCase)`** [L44-75]
- **test `SelectionTests.test_unset_level_keeps_the_configuration_fingerprint`** [L45-49]: `def test_unset_level_keeps_the_configuration_fingerprint(self)`
- **test `SelectionTests.test_chosen_level_is_stored_mirrored_and_changes_the_fingerprint`** [L51-60]: `def test_chosen_level_is_stored_mirrored_and_changes_the_fingerprint(self)`
- **test `SelectionTests.test_unsupported_levels_are_rejected`** [L62-66]: `def test_unsupported_levels_are_rejected(self)`
- **test `SelectionTests.test_catalogue_lists_levels_and_default`** [L68-75]: `def test_catalogue_lists_levels_and_default(self)`
- **class `AdapterTests(unittest.TestCase)`** [L78-128]
- **test `AdapterTests.test_builder_passes_the_level_to_the_openai_request`** [L79-94]: `def test_builder_passes_the_level_to_the_openai_request(self)`
- **test `AdapterTests.test_builder_refuses_a_level_for_a_provider_without_one`** [L96-100]: `def test_builder_refuses_a_level_for_a_provider_without_one(self)`
- **test `AdapterTests.test_unit_review_builds_its_adapter_with_the_role_level`** [L102-117]: `def test_unit_review_builds_its_adapter_with_the_role_level(self)`
- **test `AdapterTests.test_every_runtime_adapter_build_passes_a_reasoning_level`** [L119-128]: `def test_every_runtime_adapter_build_passes_a_reasoning_level(self)`

