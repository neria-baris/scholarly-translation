# `scholarly_translation/account/google_auth.py`

- Source: [scholarly_translation/account/google_auth.py](../../../../../scholarly_translation/account/google_auth.py)
- Kind: python
- Lines: 328

## Module docstring

> Google installed-app OAuth 2.0 (loopback redirect, S256 PKCE), stdlib only.

## Imports

### Internal (repo files)

- `from scholarly_translation.models.key_store import WindowsCredentialStore` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 324, via unique basename) (inside a function)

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

- **class `SignInError(Exception)`** [L39-44] - Sign-in failed. ``reason`` is a short machine-readable code.
- **method `SignInError.__init__`** [L42-44]: `def __init__(self, reason: str, message: str = '')`
- **class `SignedOut(Exception)`** [L47-48] - No usable credentials (never signed in, signed out, or refresh revoked).
- **class `AccountConfigError(Exception)`** [L51-52]
- **class `GoogleClientConfig`** [L56-80] decorators: @dataclass(frozen=True)
- **method `GoogleClientConfig.__repr__`** [L60-61]: `def __repr__(self) -> str`
- **method `GoogleClientConfig.load`** [L64-80]: `def load(cls, config_path: 'str | Path | None' = None, environ: Optional[Mapping[str, str]] = None)` decorators: @classmethod
- **class `Account`** [L84-87] decorators: @dataclass(frozen=True)
- **class `PendingSignIn`** [L91-97] decorators: @dataclass(frozen=True)
- **method `PendingSignIn.__repr__`** [L96-97]: `def __repr__(self) -> str`
- **function `urllib_transport`** [L100-117]: `def urllib_transport(method: str, url: str, form: Optional[Mapping[str, str]] = None) -> 'tuple[int, dict]'`
- **function `_b64url`** [L120-121]: `def _b64url(data: bytes) -> str`
- **function `_jwt_claims`** [L124-133]: `def _jwt_claims(id_token: object) -> dict`
- **class `GoogleAccount`** [L136-317]
- **method `GoogleAccount.__init__`** [L137-147]: `def __init__(self, config: GoogleClientConfig, store, transport: Transport = urllib_transport, clock: Callable[[], float] = time.time)` - ``store`` needs load_all()/save(key, value)/delete(key), e.g.
- **method `GoogleAccount.account`** [L151-152]: `def account(self) -> Optional[Account]` decorators: @property
- **method `GoogleAccount.signed_in`** [L155-156]: `def signed_in(self) -> bool` decorators: @property
- **method `GoogleAccount._stored`** [L158-162]: `def _stored(self) -> dict`
- **method `GoogleAccount._parse_entry`** [L165-172]: `def _parse_entry(raw: str) -> Optional[dict]` decorators: @staticmethod
- **method `GoogleAccount.restore`** [L174-182]: `def restore(self) -> Optional[Account]` - Re-adopt a stored account without network access (access token is fetched lazily).
- **method `GoogleAccount.begin_sign_in`** [L185-202]: `def begin_sign_in(self, redirect_uri: str) -> 'tuple[str, PendingSignIn]'`
- **method `GoogleAccount.complete_sign_in`** [L204-241]: `def complete_sign_in(self, pending: PendingSignIn, query: 'Mapping[str, str] | str') -> Account`
- **method `GoogleAccount._validate_claims`** [L243-260]: `def _validate_claims(self, claims: dict) -> dict`
- **method `GoogleAccount.access_token`** [L263-289]: `def access_token(self) -> str`
- **method `GoogleAccount.invalidate_access_token`** [L291-294]: `def invalidate_access_token(self) -> None` - Forget the cached access token (an API answered 401); the next
- **method `GoogleAccount.sign_out`** [L296-307]: `def sign_out(self) -> None`
- **method `GoogleAccount._drop_local`** [L309-310]: `def _drop_local(self) -> None`
- **method `GoogleAccount._forget`** [L312-317]: `def _forget(self, sub: str) -> None`
- **function `default_google_store`** [L320-328]: `def default_google_store()` - Windows Credential Manager store for Google tokens, or None elsewhere.

