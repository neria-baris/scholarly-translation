# `scholarly_translation/comics/typeset.py`

- Source: [scholarly_translation/comics/typeset.py](../../../../../scholarly_translation/comics/typeset.py)
- Kind: python
- Lines: 559

## Module docstring

> COMIC-B: typeset translated text into comic regions and render the page
> (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 19, via relative)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 20, via relative)
- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 373, via relative) (inside a function)
- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 403, via relative) (inside a function)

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

- [scholarly_translation/comics/edit.py](edit.py.md) (line 384, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 74, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 597, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 649, import)
- [tests/comics/test_comic_chain.py](../../tests/comics/test_comic_chain.py.md) (line 7, import)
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
- **function `_width`** [L57-58]: `def _width(font, text, rtl)`
- **function `_max_size`** [L61-65]: `def _max_size(region, page_height, font_path)` - Largest size whose line pitch stays within about 1.05x the source line pitch
- **class `_Area`** [L70-104] - Where text may go: interior spans per sampled row, or a plain rectangle.
- **method `_Area.__init__`** [L73-87]: `def __init__(self, region)`
- **method `_Area.span`** [L89-104]: `def span(self, y0, y1, strict=True)` - Common x-span of all rows covering [y0, y1); None when outside the area.
- **function `_avail`** [L107-112]: `def _avail(span)`
- **function `_wrap`** [L117-160]: `def _wrap(text, font, rtl, avail, split=True)` - Greedy word wrap on logical text; ``avail(i)`` is line i's width or None (fail).
- **function `_make_lines`** [L163-168]: `def _make_lines(texts, font, rtl, tops, xcs)`
- **function `_bounds`** [L171-173]: `def _bounds(lines, lh, grow=0)`
- **function `_layout`** [L176-182]: `def _layout(style, size, lh, lines, box, overflow, font_path, rtl)`
- **function `_try_block`** [L187-203]: `def _try_block(area, text, font, rtl, lh, cy, strict=True)` - Wrap into n lines centred on cy; first n whose wrap gives exactly n lines.
- **function `_fit_bubble`** [L206-251]: `def _fit_bubble(region, text, font_path, rtl, page_height, page_width=None)`
- **function `_fit_box`** [L254-300]: `def _fit_box(region, text, font_path, rtl, page_height, page_width)`
- **function `_fit_subtitle`** [L303-332]: `def _fit_subtitle(region, text, font_path, rtl, page_height, page_width)`
- **function `fit`** [L335-342]: `def fit(region, text, font_path, rtl, page_height, page_width=None) -> dict` - Layout of ``text`` in ``region`` (contract COMIC-B). ``page_width`` is optional and,
- **function `capacity`** [L345-359]: `def capacity(region, font_path, rtl, page_height) -> int` - Approximate characters that fit at a comfortable size (a length hint for the prompt).
- **function `_luminance`** [L364-365]: `def _luminance(color)`
- **function `_erase_ink`** [L368-395]: `def _erase_ink(image, region)` - Erase only the lettering's ink: dark components inside the lettering box (grown a few
- **function `_erase_balloon`** [L398-456]: `def _erase_balloon(image, region, protected=())` - Erase ALL lettering inside the balloon's free light area, whether or not it was part of
- **function `_erase_bubble`** [L459-475]: `def _erase_bubble(draw, region, size)`
- **function `trim_to_ink`** [L478-513]: `def trim_to_ink(region, erased, key='interior', band=None)` - Cut a region's text area (``key``) to pixels free of drawn lines in ``erased`` (the page
- **function `erase_balloons`** [L516-525]: `def erase_balloons(image, regions)` - Erase every balloon's lettering in place (independent of the translation). Lettering
- **function `render_page`** [L528-559]: `def render_page(image, regions, erase=True) -> Image.Image` - Erase the source lettering and draw the translations on a copy of ``image``

