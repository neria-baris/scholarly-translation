# `scholarly_translation/account/openai_auth.py`

- Source: [scholarly_translation/account/openai_auth.py](../../../../../scholarly_translation/account/openai_auth.py)
- Kind: python
- Lines: 440

## Module docstring

> Sign in with ChatGPT (OpenAI public client, loopback redirect, S256 PKCE), stdlib only.

## Imports

### Internal (repo files)

- `from ..app_paths import tls_context` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 29, via relative)
- `from scholarly_translation.app_paths import data_root` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 435, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `base64` (lines 12)
- `ctypes` (lines 140, 141)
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
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 69, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 9, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 141, import)
- [tests/account/test_openai_auth.py](../../tests/account/test_openai_auth.py.md) (line 476, import)
- [tests/models/test_chatgpt_plan.py](../../tests/models/test_chatgpt_plan.py.md) (line 4, import)
- [tests/update/test_app_paths.py](../../tests/update/test_app_paths.py.md) (line 29, import)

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

- **class `OpenAISignInError(Exception)`** [L50-55] - Sign-in or refresh failed. ``reason`` is a short machine-readable code.
- **method `OpenAISignInError.__init__`** [L53-55]: `def __init__(self, reason: str, message: str = '')`
- **class `OpenAISignedOut(Exception)`** [L58-59] - No usable credentials (never signed in, signed out, or refresh rejected).
- **class `PendingOpenAISignIn`** [L63-71] decorators: @dataclass(frozen=True)
- **method `PendingOpenAISignIn.__repr__`** [L70-71]: `def __repr__(self) -> str`
- **function `urllib_transport`** [L74-91]: `def urllib_transport(method: str, url: str, form: Optional[Mapping[str, str]] = None) -> 'tuple[int, dict]'`
- **function `_b64url`** [L94-95]: `def _b64url(data: bytes) -> str`
- **function `_jwt_claims`** [L98-107]: `def _jwt_claims(id_token: object) -> dict`
- **function `_error_code`** [L110-114]: `def _error_code(body: Mapping) -> str`
- **function `_scope_set`** [L117-118]: `def _scope_set(scope: object) -> set`
- **function `_expires_in`** [L121-125]: `def _expires_in(body: Mapping) -> float`
- **class `DpapiAccountStore`** [L129-220] - One DPAPI-protected record (current user) plus a non-secret host id file.
- **method `DpapiAccountStore.__init__`** [L135-136]: `def __init__(self, directory)`
- **method `DpapiAccountStore._blob_api`** [L139-176]: `def _blob_api()` decorators: @staticmethod
- **method `DpapiAccountStore.load`** [L178-188]: `def load(self) -> dict`
- **method `DpapiAccountStore.save`** [L190-193]: `def save(self, record: Mapping) -> None`
- **method `DpapiAccountStore.host_id`** [L195-204]: `def host_id(self) -> str`
- **method `DpapiAccountStore._write_atomic`** [L206-220]: `def _write_atomic(self, name: str, data: bytes) -> None`
- **class `OpenAIAccount`** [L224-427]
- **method `OpenAIAccount.__init__`** [L225-235]: `def __init__(self, store, transport: Transport = urllib_transport, clock: Callable[[], float] = time.time)` - ``store`` needs load() -> dict, save(dict) and host_id() -> str,
- **method `OpenAIAccount.__repr__`** [L237-238]: `def __repr__(self) -> str`
- **method `OpenAIAccount._save_pending`** [L240-247]: `def _save_pending(self) -> None` - OpenAI accepts only the newest refresh token: until a save succeeds it lives here alone.
- **method `OpenAIAccount._record`** [L249-257]: `def _record(self) -> dict`
- **method `OpenAIAccount._keep_identity_only`** [L259-267]: `def _keep_identity_only(self, record: Mapping) -> None` - Drop all tokens but keep the issued client id (host id lives apart).
- **method `OpenAIAccount.status`** [L270-279]: `def status(self) -> dict`
- **method `OpenAIAccount.begin_sign_in`** [L282-306]: `def begin_sign_in(self, redirect_uri: str) -> 'tuple[str, PendingOpenAISignIn]'`
- **method `OpenAIAccount.complete_sign_in`** [L308-358]: `def complete_sign_in(self, pending: PendingOpenAISignIn, query: 'Mapping[str, str] | str') -> dict`
- **method `OpenAIAccount._validate_claims`** [L360-378]: `def _validate_claims(self, claims: dict, client_id: str, nonce: str) -> dict`
- **method `OpenAIAccount.access_token`** [L381-410]: `def access_token(self) -> str`
- **method `OpenAIAccount.invalidate_access_token`** [L412-414]: `def invalidate_access_token(self) -> None`
- **method `OpenAIAccount.sign_out`** [L416-427]: `def sign_out(self) -> None`
- **function `default_openai_account`** [L430-440]: `def default_openai_account() -> Optional[OpenAIAccount]` - The Windows-protected account, or None where the feature is unsupported.

