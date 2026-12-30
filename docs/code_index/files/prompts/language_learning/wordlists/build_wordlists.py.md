# `prompts/language_learning/wordlists/build_wordlists.py`

- Source: [prompts/language_learning/wordlists/build_wordlists.py](../../../../../../prompts/language_learning/wordlists/build_wordlists.py)
- Kind: python
- Lines: 165

## Module docstring

> Reproduce the licensed 500-word reference lists; not a runtime dependency.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `argparse` (lines 8)
- `hashlib` (lines 9)
- `json` (lines 10)
- `pathlib` (lines 11)
- `re` (lines 12)
- `unicodedata` (lines 13)
- `urllib` (lines 14)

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

- `HERE`
- `LANGUAGES`
- `LICENSE_URL`
- `RAW_BASE`
- `ROOT`
- `SNAPSHOTS`
- `SOURCE_COMMIT`
- `SOURCE_REPO`
- `YIDDISH_API`
- `YIDDISH_REVISION`
- `YIDDISH_SNAPSHOT`
- `YIDDISH_URL`

## Classes and functions

- **function `lexical_token`** [L35-45]: `def lexical_token(word: str) -> bool` - Retain letters with optional internal apostrophes/hyphens; no digits.
- **function `select_words`** [L48-69]: `def select_words(text: str) -> list[dict]`
- **function `fetch`** [L72-80]: `def fetch(url: str, target: Path) -> None`
- **function `main`** [L83-161]: `def main() -> None`

