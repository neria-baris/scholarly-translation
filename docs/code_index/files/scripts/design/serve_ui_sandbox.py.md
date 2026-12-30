# `scripts/design/serve_ui_sandbox.py`

- Source: [scripts/design/serve_ui_sandbox.py](../../../../../scripts/design/serve_ui_sandbox.py)
- Kind: python
- Lines: 41

## Module docstring

> Serve the real web UI from this checkout against a throwaway data folder, for design checks.

## Imports

### Internal (repo files)

- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 27, via sys.path edit) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `argparse` (lines 10)
- `http` (lines 26)
- `os` (lines 11)
- `pathlib` (lines 13)
- `sys` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 25: `str(Path(__file__).resolve().parents[2])` -> `.`

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `main`** [L16-37]: `def main() -> int`

