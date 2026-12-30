# `scholarly_translation/ui/gui.py`

- Source: [scholarly_translation/ui/gui.py](../../../../../scholarly_translation/ui/gui.py)
- Kind: python
- Lines: 149

## Module docstring

> Declarative command forms for the local browser UI.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 3)
- `dataclasses` (lines 6)
- `sys` (lines 5)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](web_ui.py.md) (line 22, import)
- [tests/ui/test_web_ui.py](../../tests/ui/test_web_ui.py.md) (line 13, import)

## Top-level constants

- `LANGUAGES`
- `PROVIDERS`
- `STEPS`

## Classes and functions

- **class `Field`** [L14-20] decorators: @dataclass(frozen=True)
- **class `Step`** [L24-29] decorators: @dataclass(frozen=True)
- **function `field`** [L32-34]: `def field(key: str, label: str, flag: str = '', kind: str = 'file', required: bool = False, values: tuple[str, ...] = ()) -> Field`
- **function `build_command`** [L125-149]: `def build_command(step: Step, values: dict[str, str], output: str) -> list[str]` - Build an argv list. No shell interpretation of user-controlled paths or text.

