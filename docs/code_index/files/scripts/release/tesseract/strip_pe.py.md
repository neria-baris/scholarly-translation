# `scripts/release/tesseract/strip_pe.py`

- Source: [scripts/release/tesseract/strip_pe.py](../../../../../../scripts/release/tesseract/strip_pe.py)
- Kind: python
- Lines: 94

## Module docstring

> Remove debug information from MinGW-built 64-bit Windows PE files.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `pefile` (lines 32)

### Standard library

- `__future__` (lines 14)
- `pathlib` (lines 19)
- `shutil` (lines 16)
- `struct` (lines 17)
- `sys` (lines 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scripts/release/tesseract/build_bundle.py](build_bundle.py.md) (line 32, import)

## Top-level constants

- `DISCARDABLE`
- `PE32_PLUS`
- `SECURITY`

## Classes and functions

- **class `StripError(Exception)`** [L26-27]
- **function `strip_file`** [L30-77]: `def strip_file(source: Path, target: Path) -> tuple[int, int]` - Write a stripped copy of ``source`` to ``target``; return (old, new) sizes.
- **function `main`** [L80-90]: `def main(argv=None) -> int`

