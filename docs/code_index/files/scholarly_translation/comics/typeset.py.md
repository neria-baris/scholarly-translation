# `scholarly_translation/comics/typeset.py`

- Source: [scholarly_translation/comics/typeset.py](../../../../../scholarly_translation/comics/typeset.py)
- Kind: python
- Lines: 596

## Module docstring

> COMIC-B: typeset translated text into comic regions and render the page
> (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 19, via relative)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 20, via relative)
- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 379, via relative) (inside a function)
- `from .detect import MAX_DARK, _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 449, via relative) (inside a function)

### External (third-party)

- `PIL` (lines 17)

### Standard library

- `__future__` (lines 10)
- `bisect` (lines 12)
- `functools` (lines 13)
- `math` (lines 14)
- `pathlib` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/edit.py](edit.py.md) (line 395, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 83, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 824, import)
- [tests/comics/test_comic_chain.py](../../tests/comics/test_comic_chain.py.md) (line 7, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)
- [tests/comics/test_comic_typeset.py](../../tests/comics/test_comic_typeset.py.md) (line 8, import)

## Top-level constants

- `ERASE_GROW`
- `FONT_DIR`
- `HEBREW_FONT`
- `LATIN_FONT`
- `TYPESET_VERSION`
- `_GLYPH_FALLBACKS`

## Classes and functions

- **function `font_for`** [L30-31]: `def font_for(target_code) -> Path`
- **function `min_font_px`** [L34-35]: `def min_font_px(page_height) -> int`
- **function `_font`** [L39-40]: `def _font(path, size)` decorators: @functools.lru_cache(maxsize=256)
- **function `_line_height`** [L43-45]: `def _line_height(font)`
- **function `_visual`** [L51-54]: `def _visual(text, rtl)`
- **function `_width`** [L58-59]: `def _width(font, text, rtl)` decorators: @functools.lru_cache(maxsize=100000)
- **function `_max_size`** [L62-66]: `def _max_size(region, page_height, font_path)` - Largest size whose line pitch stays within about 1.05x the source line pitch
- **class `_Area`** [L71-105] - Where text may go: interior spans per sampled row, or a plain rectangle.
- **method `_Area.__init__`** [L74-88]: `def __init__(self, region)`
- **method `_Area.span`** [L90-105]: `def span(self, y0, y1, strict=True)` - Common x-span of all rows covering [y0, y1); None when outside the area.
- **function `_avail`** [L108-113]: `def _avail(span)`
- **function `_wrap`** [L118-157]: `def _wrap(text, font, rtl, avail, split=True)` - Greedy word wrap on logical text; ``avail(i)`` is line i's width or None (fail).
- **function `_make_lines`** [L160-165]: `def _make_lines(texts, font, rtl, tops, xcs)`
- **function `_bounds`** [L168-170]: `def _bounds(lines, lh, grow=0)`
- **function `_layout`** [L173-179]: `def _layout(style, size, lh, lines, box, overflow, font_path, rtl)`
- **function `_least_lines`** [L184-187]: `def _least_lines(area, text, font, rtl)` - Fewer lines than this cannot hold the text, whatever their place.
- **function `_try_block`** [L190-206]: `def _try_block(area, text, font, rtl, lh, cy, strict=True, least=1)` - Wrap into n lines centred on cy; first n (from ``least``) whose wrap gives exactly n lines.
- **function `_fit_bubble`** [L209-257]: `def _fit_bubble(region, text, font_path, rtl, page_height, page_width=None)`
- **function `_fit_box`** [L260-306]: `def _fit_box(region, text, font_path, rtl, page_height, page_width)`
- **function `_fit_subtitle`** [L309-338]: `def _fit_subtitle(region, text, font_path, rtl, page_height, page_width)`
- **function `fit`** [L341-348]: `def fit(region, text, font_path, rtl, page_height, page_width=None) -> dict` - Layout of ``text`` in ``region`` (contract COMIC-B). ``page_width`` is optional and,
- **function `capacity`** [L351-365]: `def capacity(region, font_path, rtl, page_height) -> int` - Approximate characters that fit at a comfortable size (a length hint for the prompt).
- **function `_luminance`** [L370-371]: `def _luminance(color)`
- **function `_erase_ink`** [L374-401]: `def _erase_ink(image, region)` - Erase only the lettering's ink: dark components inside the lettering box (grown a few
- **function `_drop_punctuation`** [L404-441]: `def _drop_punctuation(line_height, dark, stats, own, outside, keep)` - Take out of ``outside`` the punctuation of the words ``own``: a full stop under a column of
- **function `_erase_balloon`** [L444-511]: `def _erase_balloon(image, region, protected=())` - Erase ALL lettering inside the balloon's free light area, whether or not it was part of
- **function `trim_to_ink`** [L514-549]: `def trim_to_ink(region, erased, key='interior', band=None)` - Cut a region's text area (``key``) to pixels free of drawn lines in ``erased`` (the page
- **function `erase_balloons`** [L552-562]: `def erase_balloons(image, regions)` - Erase every balloon's lettering in place (independent of the translation). Lettering
- **function `render_page`** [L565-596]: `def render_page(image, regions, erase=True) -> Image.Image` - Erase the source lettering and draw the translations on a copy of ``image``

