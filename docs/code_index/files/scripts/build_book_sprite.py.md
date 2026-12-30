# `scripts/build_book_sprite.py`

- Source: [scripts/build_book_sprite.py](../../../../scripts/build_book_sprite.py)
- Kind: python
- Lines: 162

## Module docstring

> Build code-native pixel art modelled on the user's gold/cream book reference.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `math` (lines 9)
- `pathlib` (lines 8)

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

- `COLORS`
- `FRAME_COUNT`

## Classes and functions

- **function `polygon`** [L21-23]: `def polygon(points, color)`
- **function `rect`** [L26-28]: `def rect(x, y, width, height, color)`
- **function `mirror`** [L31-32]: `def mirror(svg)`
- **function `ease`** [L35-36]: `def ease(t)`
- **function `closed`** [L39-55]: `def closed(back=False)`
- **function `page_stack`** [L58-69]: `def page_stack(x, color='p1')`
- **function `inside_cover`** [L72-75]: `def inside_cover(x)`
- **function `leaf`** [L78-98]: `def leaf(hinge, u, thick=1, top=TOP, bottom=BOTTOM, width=PAGE)`
- **function `opening`** [L101-129]: `def opening(n, back=False)`
- **function `open_spread`** [L132-133]: `def open_spread()`
- **function `turn`** [L136-140]: `def turn(n)`
- **function `build`** [L143-156]: `def build()`

