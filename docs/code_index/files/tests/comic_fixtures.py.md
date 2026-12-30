# `tests/comic_fixtures.py`

- Source: [tests/comic_fixtures.py](../../../../tests/comic_fixtures.py)
- Kind: python
- Lines: 161

## Module docstring

> Synthetic comic pages for the COMIC tests (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `PIL` (lines 14)

### Standard library

- `__future__` (lines 9)
- `dataclasses` (lines 11)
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

- none

## Top-level constants

- `BALLOON_FILL`
- `CAPTION_FILL`
- `FONT_DIR`
- `INK`
- `LATIN_FONT`

## Classes and functions

- **class `Truth`** [L24-32] decorators: @dataclass
- **class `FixturePage`** [L36-43] decorators: @dataclass
- **method `FixturePage.truth`** [L42-43]: `def truth(self, kind)`
- **function `_hatch`** [L46-49]: `def _hatch(draw, box, spacing, color=(120, 120, 120))`
- **function `_text_block`** [L53-69]: `def _text_block(draw, lines, font, center, line_gap)` - Draw centred lines; return the union of their ink boxes and the line height.
- **function `make_page`** [L72-137]: `def make_page(scale: float = 1.0) -> FixturePage`
- **function `box_iou`** [L140-144]: `def box_iou(a, b)`
- **function `inside_ellipse`** [L147-151]: `def inside_ellipse(box, x, y)`
- **function `inside_container`** [L154-161]: `def inside_container(truth, x, y)` - True when point (x, y) is within the truth's balloon/caption shape.

