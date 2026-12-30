# `scholarly_translation/budget/usage.py`

- Source: [scholarly_translation/budget/usage.py](../../../../../scholarly_translation/budget/usage.py)
- Kind: python
- Lines: 59

## Module docstring

> Append-only usage event logging.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
- `dataclasses` (lines 10)
- `datetime` (lines 11)
- `json` (lines 9)
- `pathlib` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 15, import)

## Top-level constants

- none

## Classes and functions

- **class `UsageEvent`** [L16-52] decorators: @dataclass(frozen=True)
- **method `UsageEvent.__post_init__`** [L31-35]: `def __post_init__(self) -> None`
- **method `UsageEvent.to_dict`** [L37-52]: `def to_dict(self) -> dict`
- **function `append_usage`** [L55-59]: `def append_usage(event: UsageEvent, path: Path) -> None`

