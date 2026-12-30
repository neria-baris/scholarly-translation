# `tests/models/test_model_config.py`

- Source: [tests/models/test_model_config.py](../../../../../tests/models/test_model_config.py)
- Kind: python
- Lines: 291

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import AnthropicTextGenerationAdapter, OpenAICompatibleTextGenerationAdapter, OpenAIConfigurationError, OpenAITextGenerationAdapter, TextGenerationResult, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 8, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, PersistentBudget, RuntimeCache` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 16, via unique basename)
- `from scholarly_translation.review.review_qa import build_candidate_comparison_request_for_role, build_chapter_qa_request_for_role, build_unit_review_request_for_role, run_candidate_comparison, run_chapter_qa, run_unit_review` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 17, via unique basename)
- `from scholarly_translation.models.config import ModelConfigError, ModelConfiguration, ProviderDefinition, load_model_configuration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 25, via unique basename)
- `from scholarly_translation.translate.translation import compute_cache_key` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 31, via unique basename)
- `from scholarly_translation.models import catalog` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 207, via unique basename) (inside a function)
- `from scholarly_translation.models import catalog` -> [scholarly_translation/models/catalog.py](../../scholarly_translation/models/catalog.py.md) (line 276, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `os` (lines 1)
- `pathlib` (lines 4)
- `tempfile` (lines 2)
- `types` (lines 5)
- `unittest` (lines 3, 6)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- `__import__` line 95: `json`

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `capabilities`** [L34-36]: `def capabilities(context=1000, usable=800, output=200)`
- **function `configuration`** [L39-62]: `def configuration()`
- **class `ConfigTests(unittest.TestCase)`** [L65-110]
- **test `ConfigTests.test_roles_resolve_independently_and_may_share_model`** [L66-73]: `def test_roles_resolve_independently_and_may_share_model(self)`
- **test `ConfigTests.test_capabilities_are_configurable_not_universal`** [L75-78]: `def test_capabilities_are_configurable_not_universal(self)`
- **test `ConfigTests.test_missing_role_has_no_fallback`** [L80-84]: `def test_missing_role_has_no_fallback(self)`
- **test `ConfigTests.test_missing_credential_names_provider_and_env_not_secret`** [L86-90]: `def test_missing_credential_names_provider_and_env_not_secret(self)`
- **test `ConfigTests.test_json_loader_and_round_trip`** [L92-97]: `def test_json_loader_and_round_trip(self)`
- **test `ConfigTests.test_repository_example_is_valid`** [L99-105]: `def test_repository_example_is_valid(self)`
- **test `ConfigTests.test_compatible_endpoint_rejects_embedded_credentials`** [L107-110]: `def test_compatible_endpoint_rejects_embedded_credentials(self)`
- **class `_ResponsesClient`** [L113-122]
- **method `_ResponsesClient.__init__`** [L114-116]: `def __init__(self)`
- **method `_ResponsesClient.create`** [L118-122]: `def create(self, **kwargs)`
- **class `_AnthropicClient`** [L125-133]
- **method `_AnthropicClient.__init__`** [L126-128]: `def __init__(self)`
- **method `_AnthropicClient.create`** [L130-133]: `def create(self, **kwargs)`
- **class `_ChatClient`** [L136-145]
- **method `_ChatClient.__init__`** [L137-139]: `def __init__(self)`
- **method `_ChatClient.create`** [L141-145]: `def create(self, **kwargs)`
- **class `AdapterDispatchTests(unittest.TestCase)`** [L148-243]
- **test `AdapterDispatchTests.test_openai_dispatch_uses_configured_model`** [L149-155]: `def test_openai_dispatch_uses_configured_model(self)`
- **test `AdapterDispatchTests.test_anthropic_dispatch_uses_messages_shape`** [L157-163]: `def test_anthropic_dispatch_uses_messages_shape(self)`
- **test `AdapterDispatchTests.test_deepseek_without_base_url_never_uses_the_openai_address`** [L165-167]: `def test_deepseek_without_base_url_never_uses_the_openai_address(self)`
- **test `AdapterDispatchTests.test_deepseek_dispatch_uses_compatible_chat_shape`** [L169-175]: `def test_deepseek_dispatch_uses_compatible_chat_shape(self)`
- **test `AdapterDispatchTests.test_named_compatible_provider_dispatch`** [L177-183]: `def test_named_compatible_provider_dispatch(self)`
- **test `AdapterDispatchTests.test_missing_credential_fails_without_fallback`** [L185-189]: `def test_missing_credential_fails_without_fallback(self)`
- **test `AdapterDispatchTests.test_provider_and_model_change_cache_identity`** [L191-199]: `def test_provider_and_model_change_cache_identity(self)`
- **test `AdapterDispatchTests.test_unknown_model_gets_a_labelled_conservative_price_and_still_caches`** [L201-231]: `def test_unknown_model_gets_a_labelled_conservative_price_and_still_caches(self)`
- **test `AdapterDispatchTests.test_named_openai_provider_can_cache_with_requested_identity`** [L233-243]: `def test_named_openai_provider_can_cache_with_requested_identity(self)`
- **class `SessionCRoleIntegrationTests(unittest.TestCase)`** [L246-291]
- **test `SessionCRoleIntegrationTests.test_unit_review_resolves_semantic_reviewer_and_records_capabilities`** [L247-254]: `def test_unit_review_resolves_semantic_reviewer_and_records_capabilities(self)`
- **test `SessionCRoleIntegrationTests.test_candidate_comparison_resolves_candidate_evaluator_provenance`** [L256-282]: `def test_candidate_comparison_resolves_candidate_evaluator_provenance(self)`
- **test `SessionCRoleIntegrationTests.test_chapter_qa_resolves_chapter_role_without_call_when_off`** [L284-291]: `def test_chapter_qa_resolves_chapter_role_without_call_when_off(self)`

