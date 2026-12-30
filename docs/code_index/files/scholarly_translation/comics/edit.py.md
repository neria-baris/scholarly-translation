# `scholarly_translation/comics/edit.py`

- Source: [scholarly_translation/comics/edit.py](../../../../../scholarly_translation/comics/edit.py)
- Kind: python
- Lines: 615

## Module docstring

> COMIC sign editing (audit/contracts/comic_sign_edit.md).

## Imports

### Internal (repo files)

- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 306, via relative) (inside a function)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 394, via relative) (inside a function)
- `from .typeset import font_for, _font` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 395, via relative) (inside a function)
- `from ..models.adapter import ImagePrompt` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 425, via relative) (inside a function)
- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 506, via relative) (inside a function)

### External (third-party)

- `PIL` (lines 21, 279, 569)

### Standard library

- `__future__` (lines 11)
- `base64` (lines 13)
- `hashlib` (lines 14)
- `io` (lines 15)
- `json` (lines 16)
- `math` (lines 304, 451, 505)
- `os` (lines 17)
- `pathlib` (lines 19)
- `re` (lines 432)
- `statistics` (lines 305, 363, 475)
- `time` (lines 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 34, import)
- [tests/comics/test_comic_edit.py](../../tests/comics/test_comic_edit.py.md) (line 12, import)

## Top-level constants

- `CLEAN_PROMPT`
- `COMPOSITION_LIMIT`
- `EDGE_LIMIT`
- `EDIT_MODEL`
- `EDIT_TIMEOUT_SECONDS`
- `EDIT_VERSION`
- `QUAD_PROMPT`
- `RATES_PER_MILLION`
- `UNKNOWN_EDIT_USD`
- `_SIZES`

## Classes and functions

- **class `SignEditError(RuntimeError)`** [L35-36] - A sign could not be edited (the caller falls back to a backing patch).
- **function `_shape`** [L39-41]: `def _shape(width, height)`
- **function `edit_request`** [L44-68]: `def edit_request(image, region, text, language_name='Hebrew', rtl=True)` - ``(crop_box, image_png, mask_png, prompt, size)`` for one sign region of the output page.
- **function `_png`** [L71-74]: `def _png(image)`
- **function `_usage`** [L77-87]: `def _usage(response)`
- **function `estimate_cost`** [L90-97]: `def estimate_cost(usage)`
- **class `SignEditor`** [L100-265] - Masked image edits with a cache and a spending ceiling. ``client`` has ``images.edit``.
- **method `SignEditor.__init__`** [L103-107]: `def __init__(self, state_dir, client, budget_usd=1.0, quality='medium', model=EDIT_MODEL)`
- **method `SignEditor.spent`** [L109-116]: `def spent(self)`
- **method `SignEditor._request`** [L118-153]: `def _request(self, region, crop_png, mask_png, prompt, size, purpose, quality=None)` - One cached masked edit; returns the result PNG bytes.
- **method `SignEditor.edit`** [L155-204]: `def edit(self, image, region, text, language_name='Hebrew', rtl=True, locate=None)` - Re-letter one sign of ``image`` in place; returns the method used ("redraw" or
- **method `SignEditor._precise`** [L207-237]: `def _precise(self, image, region, text, language_name, rtl, box, crop_png, size, quad)` - Masked edit limited to the located lettering polygon, high quality, a prompt insisting
- **method `SignEditor._clean_and_letter`** [L239-265]: `def _clean_and_letter(self, image, region, text, rtl, box, crop_png, size, quad)` - Fallback with a located quadrilateral: clean only the lettering polygon (locally on a
- **function `outside_change`** [L277-285]: `def outside_change(crop_png, result_png, mask_png)` - Mean grey difference between the crop and the model's result OUTSIDE the mask hole.
- **function `_paste`** [L288-296]: `def _paste(image, box, region, result_png)`
- **function `lettering_geometry`** [L299-339]: `def lettering_geometry(image, region)` - The original lettering of ``region`` as a slanted line of letters: centre, baseline angle
- **function `surface_is_light`** [L342-358]: `def surface_is_light(image, geometry, share=0.6)` - True when the surface right around the letters is mostly light (a plain sign or awning),
- **function `clean_locally`** [L361-376]: `def clean_locally(image, geometry)` - Paint the dark pixels of each letter (slightly grown) with the surface's light colour.
- **function `letters_mask`** [L379-388]: `def letters_mask(box, geometry, size)` - Model mask (transparent = may change) covering only the letters, grown a little.
- **function `letter_text`** [L391-407]: `def letter_text(image, geometry, text, rtl=True)` - Draw ``text`` along the measured baseline: comic font, letter height about the original,
- **function `quad_prompt`** [L422-427]: `def quad_prompt(image, region, source)` - Vision prompt asking where the sign's lettering lies, as a quadrilateral; the crop is the
- **function `parse_quad`** [L430-446]: `def parse_quad(text)` - Validator: four corners in 0..1000, a non-degenerate quadrilateral.
- **function `geometry_from_quad`** [L449-461]: `def geometry_from_quad(quad, box)` - Page-coordinate polygon and lettering geometry from a 0..1000 quad over ``box``.
- **function `_polygon_mask`** [L464-469]: `def _polygon_mask(size, polygon, grow=0)`
- **function `clean_polygon_locally`** [L472-497]: `def clean_polygon_locally(image, polygon, grow)` - Paint the dark pixels inside the lettering polygon with the surface's light colour. Returns
- **function `refine_geometry`** [L500-539]: `def refine_geometry(image, geometry)` - Snap a located (approximate) lettering quadrilateral to the letters themselves: with the
- **function `local_request`** [L545-564]: `def local_request(image, region, text, language_name='Hebrew', rtl=True)` - ``(box, crop_png, prompt, size)``: the lettering with a narrow margin, nothing more.
- **function `edge_change`** [L567-575]: `def edge_change(crop_png, result_png, band_share=0.06)` - Mean grey difference in the outer band of the crop (where the patch meets the page).
- **function `_paste_whole`** [L578-585]: `def _paste_whole(image, box, result_png)` - Paste the regenerated crop whole, fading into the page over its outer few pixels.
- **function `_ink_share`** [L588-590]: `def _ink_share(image, threshold=110)`
- **function `lettering_present`** [L593-601]: `def lettering_present(crop_png, result_png, keep=0.35)` - The regenerated crop still carries lettering: the ink in its centre is at least ``keep``
- **function `no_new_patch`** [L604-615]: `def no_new_patch(crop_png, result_png, limit=0.3)` - The edit did not paint a flat backing patch over the art: the share of near-white pixels

