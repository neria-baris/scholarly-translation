# `scholarly_translation/account/openai_auth.py`

- Source: [scholarly_translation/account/openai_auth.py](../../../../../scholarly_translation/account/openai_auth.py)
- Kind: python
- Lines: 421

## Module docstring

> Sign in with ChatGPT (OpenAI public client, loopback redirect, S256 PKCE), stdlib only.

## Imports

### Internal (repo files)

- `from scholarly_translation.app_paths import data_root` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 416, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `base64` (lines 12)
- `ctypes` (lines 138, 139)
- `dataclasses` (lines 25)
- `hashlib` (lines 13)
- `json` (lines 14)
- `os` (lines 15)
- `pathlib` (lines 26)
- `secrets` (lines 16)
- `sys` (lines 17)
- `tempfile` (lines 18)
- `threading` (lines 19)
- `time` (lines 20)
- `typing` (lines 27)
- `urllib` (lines 21, 22, 23)
- `uuid` (lines 24)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/models/chatgpt_plan.py](../models/chatgpt_plan.py.md) (line 186, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 81, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 8, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 140, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 438, import)
- [tests/models/test_chatgpt_plan.py](../../tests/models/test_chatgpt_plan.py.md) (line 4, import)

## Top-level constants

- `AGENT_NAME_HINT`
- `AUTH_ENDPOINT`
- `DYNAMIC_CLIENT_ID`
- `ISSUER`
- `PLAN_SCOPE`
- `RESOURCE`
- `REVOKE_ENDPOINT`
- `SCOPES`
- `TERMINAL_REFRESH_ERRORS`
- `TOKEN_ENDPOINT`
- `_EXPIRY_SKEW`

## Classes and functions

- **class `OpenAISignInError(Exception)`** [L48-53] - Sign-in or refresh failed. ``reason`` is a short machine-readable code.
- **method `OpenAISignInError.__init__`** [L51-53]: `def __init__(self, reason: str, message: str = '')`
- **class `OpenAISignedOut(Exception)`** [L56-57] - No usable credentials (never signed in, signed out, or refresh rejected).
- **class `PendingOpenAISignIn`** [L61-69] decorators: @dataclass(frozen=True)
- **method `PendingOpenAISignIn.__repr__`** [L68-69]: `def __repr__(self) -> str`
- **function `urllib_transport`** [L72-89]: `def urllib_transport(method: str, url: str, form: Optional[Mapping[str, str]] = None) -> 'tuple[int, dict]'`
- **function `_b64url`** [L92-93]: `def _b64url(data: bytes) -> str`
- **function `_jwt_claims`** [L96-105]: `def _jwt_claims(id_token: object) -> dict`
- **function `_error_code`** [L108-112]: `def _error_code(body: Mapping) -> str`
- **function `_scope_set`** [L115-116]: `def _scope_set(scope: object) -> set`
- **function `_expires_in`** [L119-123]: `def _expires_in(body: Mapping) -> float`
- **class `DpapiAccountStore`** [L127-218] - One DPAPI-protected record (current user) plus a non-secret host id file.
- **method `DpapiAccountStore.__init__`** [L133-134]: `def __init__(self, directory)`
- **method `DpapiAccountStore._blob_api`** [L137-174]: `def _blob_api()` decorators: @staticmethod
- **method `DpapiAccountStore.load`** [L176-186]: `def load(self) -> dict`
- **method `DpapiAccountStore.save`** [L188-191]: `def save(self, record: Mapping) -> None`
- **method `DpapiAccountStore.host_id`** [L193-202]: `def host_id(self) -> str`
- **method `DpapiAccountStore._write_atomic`** [L204-218]: `def _write_atomic(self, name: str, data: bytes) -> None`
- **class `OpenAIAccount`** [L222-408]
- **method `OpenAIAccount.__init__`** [L223-232]: `def __init__(self, store, transport: Transport = urllib_transport, clock: Callable[[], float] = time.time)` - ``store`` needs load() -> dict, save(dict) and host_id() -> str,
- **method `OpenAIAccount.__repr__`** [L234-235]: `def __repr__(self) -> str`
- **method `OpenAIAccount._record`** [L237-242]: `def _record(self) -> dict`
- **method `OpenAIAccount._keep_identity_only`** [L244-251]: `def _keep_identity_only(self, record: Mapping) -> None` - Drop all tokens but keep the issued client id (host id lives apart).
- **method `OpenAIAccount.status`** [L254-263]: `def status(self) -> dict`
- **method `OpenAIAccount.begin_sign_in`** [L266-290]: `def begin_sign_in(self, redirect_uri: str) -> 'tuple[str, PendingOpenAISignIn]'`
- **method `OpenAIAccount.complete_sign_in`** [L292-341]: `def complete_sign_in(self, pending: PendingOpenAISignIn, query: 'Mapping[str, str] | str') -> dict`
- **method `OpenAIAccount._validate_claims`** [L343-361]: `def _validate_claims(self, claims: dict, client_id: str, nonce: str) -> dict`
- **method `OpenAIAccount.access_token`** [L364-391]: `def access_token(self) -> str`
- **method `OpenAIAccount.invalidate_access_token`** [L393-395]: `def invalidate_access_token(self) -> None`
- **method `OpenAIAccount.sign_out`** [L397-408]: `def sign_out(self) -> None`
- **function `default_openai_account`** [L411-421]: `def default_openai_account() -> Optional[OpenAIAccount]` - The Windows-protected account, or None where the feature is unsupported.

