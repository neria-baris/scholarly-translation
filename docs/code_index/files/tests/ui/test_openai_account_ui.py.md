# `tests/ui/test_openai_account_ui.py`

- Source: [tests/ui/test_openai_account_ui.py](../../../../../tests/ui/test_openai_account_ui.py)
- Kind: python
- Lines: 405

## Module docstring

> OPENAI-ACCOUNT builder B: server routes, credential acceptance and adapter wrapping.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 19, via unique basename)
- `from scholarly_translation.ui.web_ui import make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 20, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 13)
- `json` (lines 7)
- `pathlib` (lines 14)
- `sys` (lines 8)
- `tempfile` (lines 9)
- `threading` (lines 10)
- `types` (lines 11)
- `unittest` (lines 12, 15)
- `urllib` (lines 16, 17)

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

- `PLAN_MODULE`
- `ROOT`
- `SECRET_ACCESS`
- `TOKEN`
- `UI_DIR`

## Classes and functions

- **class `OpenAISignInError(Exception)`** [L29-32]
- **method `OpenAISignInError.__init__`** [L30-32]: `def __init__(self, reason)`
- **class `FakeOpenAIAccount`** [L35-63]
- **method `FakeOpenAIAccount.__init__`** [L36-41]: `def __init__(self, signed_in=False, plan_usage=True, email='reader@example.com')`
- **method `FakeOpenAIAccount.status`** [L43-46]: `def status(self)`
- **method `FakeOpenAIAccount.begin_sign_in`** [L48-50]: `def begin_sign_in(self, redirect_uri)`
- **method `FakeOpenAIAccount.complete_sign_in`** [L52-59]: `def complete_sign_in(self, pending, query)`
- **method `FakeOpenAIAccount.sign_out`** [L61-63]: `def sign_out(self)`
- **class `FakePlanState`** [L66-75]
- **method `FakePlanState.__init__`** [L67-69]: `def __init__(self)`
- **method `FakePlanState.snapshot`** [L71-72]: `def snapshot(self)`
- **method `FakePlanState.reset`** [L74-75]: `def reset(self)`
- **class `FakePlanAdapter`** [L78-80]
- **method `FakePlanAdapter.__init__`** [L79-80]: `def __init__(self, account, reasoning=None, **kwargs)`
- **class `FakePlanFirst`** [L83-86]
- **method `FakePlanFirst.__init__`** [L84-86]: `def __init__(self, plan_adapter, plan_state, fallback_adapter=None, auto_fallback=True)`
- **function `fake_plan_module`** [L89-94]: `def fake_plan_module()`
- **class `_plan_module_missing`** [L97-105] - Context manager: the plan module cannot be imported (touches only its own sys.modules key).
- **method `_plan_module_missing.__enter__`** [L100-102]: `def __enter__(self)`
- **method `_plan_module_missing.__exit__`** [L104-105]: `def __exit__(self, *exc)`
- **class `_fake_plan_module_patch`** [L108-117]
- **method `_fake_plan_module_patch.__enter__`** [L109-111]: `def __enter__(self)`
- **method `_fake_plan_module_patch.__exit__`** [L113-117]: `def __exit__(self, *exc)`
- **class `ServerCase(unittest.TestCase)`** [L120-167]
- **method `ServerCase.setUp`** [L121-136]: `def setUp(self)`
- **method `ServerCase.start`** [L138-146]: `def start(self, account_factory='default', plan_state='default')`
- **method `ServerCase.stop`** [L148-151]: `def stop(self)`
- **method `ServerCase.post`** [L153-160]: `def post(self, route, payload=None, token=TOKEN)`
- **method `ServerCase.get`** [L162-167]: `def get(self, path)`
- **class `RouteTests(ServerCase)`** [L170-269]
- **test `RouteTests.test_routes_require_the_ui_token`** [L171-174]: `def test_routes_require_the_ui_token(self)`
- **test `RouteTests.test_status_shape_and_no_token_leak`** [L176-187]: `def test_status_shape_and_no_token_leak(self)`
- **test `RouteTests.test_unavailable_without_account_or_module`** [L189-193]: `def test_unavailable_without_account_or_module(self)`
- **test `RouteTests.test_unavailable_when_plan_module_missing`** [L195-198]: `def test_unavailable_when_plan_module_missing(self)`
- **test `RouteTests.test_factory_exception_degrades`** [L200-204]: `def test_factory_exception_degrades(self)`
- **test `RouteTests.test_sign_in_flow_uses_127_redirect_and_resets_plan_state`** [L206-225]: `def test_sign_in_flow_uses_127_redirect_and_resets_plan_state(self)`
- **test `RouteTests.test_callback_without_pending_and_failure_page`** [L227-235]: `def test_callback_without_pending_and_failure_page(self)`
- **test `RouteTests.test_pending_sign_in_expires`** [L237-243]: `def test_pending_sign_in_expires(self)`
- **test `RouteTests.test_callback_does_not_need_token_but_routes_do`** [L245-247]: `def test_callback_does_not_need_token_but_routes_do(self)`
- **test `RouteTests.test_sign_out_resets`** [L249-253]: `def test_sign_out_resets(self)`
- **test `RouteTests.test_settings_persist_in_non_secret_json`** [L255-264]: `def test_settings_persist_in_non_secret_json(self)`
- **test `RouteTests.test_key_available_reflects_entered_key`** [L266-269]: `def test_key_available_reflects_entered_key(self)`
- **class `CredentialAndAdapterTests(ServerCase)`** [L272-370]
- **method `CredentialAndAdapterTests.setUp`** [L276-285]: `def setUp(self)`
- **method `CredentialAndAdapterTests._start`** [L287-289]: `def _start(self, source, settings, paid_confirm=None, adapter_factory=None)`
- **method `CredentialAndAdapterTests._build`** [L291-294]: `def _build(self, provider, model, **kwargs)`
- **method `CredentialAndAdapterTests.upload`** [L296-301]: `def upload(self)`
- **method `CredentialAndAdapterTests.translate`** [L303-304]: `def translate(self)`
- **method `CredentialAndAdapterTests.factory_adapter`** [L306-307]: `def factory_adapter(self)`
- **test `CredentialAndAdapterTests.test_no_account_and_no_key_still_demands_key`** [L309-313]: `def test_no_account_and_no_key_still_demands_key(self)`
- **test `CredentialAndAdapterTests.test_signed_in_without_plan_usage_still_demands_key`** [L315-318]: `def test_signed_in_without_plan_usage_still_demands_key(self)`
- **test `CredentialAndAdapterTests.test_plan_granted_replaces_key_requirement_and_wraps_without_key`** [L320-331]: `def test_plan_granted_replaces_key_requirement_and_wraps_without_key(self)`
- **test `CredentialAndAdapterTests.test_plan_with_key_falls_back_to_the_key_adapter_and_honours_setting`** [L333-343]: `def test_plan_with_key_falls_back_to_the_key_adapter_and_honours_setting(self)`
- **test `CredentialAndAdapterTests.test_not_signed_in_uses_plain_key_adapter`** [L345-351]: `def test_not_signed_in_uses_plain_key_adapter(self)`
- **test `CredentialAndAdapterTests.test_requirements_and_document_config_report_plan`** [L353-359]: `def test_requirements_and_document_config_report_plan(self)`
- **test `CredentialAndAdapterTests.test_custom_endpoint_is_never_covered_by_the_plan`** [L361-370]: `def test_custom_endpoint_is_never_covered_by_the_plan(self)`
- **class `StaticTests(unittest.TestCase)`** [L373-401]
- **method `StaticTests.setUpClass`** [L375-378]: `def setUpClass(cls)` decorators: @classmethod
- **test `StaticTests.test_translation_options_only_summarise_the_account`** [L380-387]: `def test_translation_options_only_summarise_the_account(self)`
- **test `StaticTests.test_js_wiring_uses_routes_and_never_tokens`** [L389-397]: `def test_js_wiring_uses_routes_and_never_tokens(self)`
- **test `StaticTests.test_guide_mentions_account_and_fallback`** [L399-401]: `def test_guide_mentions_account_and_fallback(self)`

