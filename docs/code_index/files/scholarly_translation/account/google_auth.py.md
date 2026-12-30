# `scholarly_translation/account/google_auth.py`

- Source: [scholarly_translation/account/google_auth.py](../../../../../scholarly_translation/account/google_auth.py)
- Kind: python
- Lines: 330

## Module docstring

> Google installed-app OAuth 2.0 (loopback redirect, S256 PKCE), stdlib only.

## Imports

### Internal (repo files)

- `from ..app_paths import tls_context` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 25, via relative)
- `from scholarly_translation.models.key_store import WindowsCredentialStore` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 326, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 9)
- `base64` (lines 11)
- `dataclasses` (lines 21)
- `hashlib` (lines 12)
- `json` (lines 13)
- `os` (lines 14)
- `pathlib` (lines 22)
- `secrets` (lines 15)
- `sys` (lines 16)
- `time` (lines 17)
- `typing` (lines 23)
- `urllib` (lines 18, 19, 20)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/account/drive_library.py](drive_library.py.md) (line 34, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 25, import)
- [tests/account/test_drive_library.py](../../tests/account/test_drive_library.py.md) (line 13, import)
- [tests/account/test_google_auth.py](../../tests/account/test_google_auth.py.md) (line 10, import)
- [tests/ui/test_account_ui.py](../../tests/ui/test_account_ui.py.md) (line 24, import)
- [tests/update/test_app_paths.py](../../tests/update/test_app_paths.py.md) (line 29, import)

## Top-level constants

- `AUTH_ENDPOINT`
- `ENV_CLIENT_ID`
- `ENV_CLIENT_SECRET`
- `GOOGLE_TARGET_PREFIX`
- `ISSUERS`
- `REVOKE_ENDPOINT`
- `SCOPES`
- `TOKEN_ENDPOINT`
- `_EXPIRY_SKEW`

## Classes and functions

- **class `SignInError(Exception)`** [L41-46] - Sign-in failed. ``reason`` is a short machine-readable code.
- **method `SignInError.__init__`** [L44-46]: `def __init__(self, reason: str, message: str = '')`
- **class `SignedOut(Exception)`** [L49-50] - No usable credentials (never signed in, signed out, or refresh revoked).
- **class `AccountConfigError(Exception)`** [L53-54]
- **class `GoogleClientConfig`** [L58-82] decorators: @dataclass(frozen=True)
- **method `GoogleClientConfig.__repr__`** [L62-63]: `def __repr__(self) -> str`
- **method `GoogleClientConfig.load`** [L66-82]: `def load(cls, config_path: 'str | Path | None' = None, environ: Optional[Mapping[str, str]] = None)` decorators: @classmethod
- **class `Account`** [L86-89] decorators: @dataclass(frozen=True)
- **class `PendingSignIn`** [L93-99] decorators: @dataclass(frozen=True)
- **method `PendingSignIn.__repr__`** [L98-99]: `def __repr__(self) -> str`
- **function `urllib_transport`** [L102-119]: `def urllib_transport(method: str, url: str, form: Optional[Mapping[str, str]] = None) -> 'tuple[int, dict]'`
- **function `_b64url`** [L122-123]: `def _b64url(data: bytes) -> str`
- **function `_jwt_claims`** [L126-135]: `def _jwt_claims(id_token: object) -> dict`
- **class `GoogleAccount`** [L138-319]
- **method `GoogleAccount.__init__`** [L139-149]: `def __init__(self, config: GoogleClientConfig, store, transport: Transport = urllib_transport, clock: Callable[[], float] = time.time)` - ``store`` needs load_all()/save(key, value)/delete(key), e.g.
- **method `GoogleAccount.account`** [L153-154]: `def account(self) -> Optional[Account]` decorators: @property
- **method `GoogleAccount.signed_in`** [L157-158]: `def signed_in(self) -> bool` decorators: @property
- **method `GoogleAccount._stored`** [L160-164]: `def _stored(self) -> dict`
- **method `GoogleAccount._parse_entry`** [L167-174]: `def _parse_entry(raw: str) -> Optional[dict]` decorators: @staticmethod
- **method `GoogleAccount.restore`** [L176-184]: `def restore(self) -> Optional[Account]` - Re-adopt a stored account without network access (access token is fetched lazily).
- **method `GoogleAccount.begin_sign_in`** [L187-204]: `def begin_sign_in(self, redirect_uri: str) -> 'tuple[str, PendingSignIn]'`
- **method `GoogleAccount.complete_sign_in`** [L206-243]: `def complete_sign_in(self, pending: PendingSignIn, query: 'Mapping[str, str] | str') -> Account`
- **method `GoogleAccount._validate_claims`** [L245-262]: `def _validate_claims(self, claims: dict) -> dict`
- **method `GoogleAccount.access_token`** [L265-291]: `def access_token(self) -> str`
- **method `GoogleAccount.invalidate_access_token`** [L293-296]: `def invalidate_access_token(self) -> None` - Forget the cached access token (an API answered 401); the next
- **method `GoogleAccount.sign_out`** [L298-309]: `def sign_out(self) -> None`
- **method `GoogleAccount._drop_local`** [L311-312]: `def _drop_local(self) -> None`
- **method `GoogleAccount._forget`** [L314-319]: `def _forget(self, sub: str) -> None`
- **function `default_google_store`** [L322-330]: `def default_google_store()` - Windows Credential Manager store for Google tokens, or None elsewhere.

