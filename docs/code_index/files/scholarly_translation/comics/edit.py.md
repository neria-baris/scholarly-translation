# `scholarly_translation/comics/edit.py`

- Source: [scholarly_translation/comics/edit.py](../../../../../scholarly_translation/comics/edit.py)
- Kind: python
- Lines: 604

## Module docstring

> COMIC sign editing (audit/contracts/comic_sign_edit.md).

## Imports

### Internal (repo files)

- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 295, via relative) (inside a function)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 383, via relative) (inside a function)
- `from .typeset import font_for, _font` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 384, via relative) (inside a function)
- `from ..models.adapter import ImagePrompt` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 414, via relative) (inside a function)
- `from .detect import _label, _otsu, _runs` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 495, via relative) (inside a function)

### External (third-party)

- `PIL` (lines 20, 268, 558)

### Standard library

- `__future__` (lines 11)
- `base64` (lines 13)
- `hashlib` (lines 14)
- `io` (lines 15)
- `json` (lines 16)
- `math` (lines 293, 440, 494)
- `pathlib` (lines 18)
- `re` (lines 421)
- `statistics` (lines 294, 352, 464)
- `time` (lines 17)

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
- `_SIZES`

## Classes and functions

- **class `SignEditError(RuntimeError)`** [L31-32] - A sign could not be edited (the caller falls back to a backing patch).
- **function `_shape`** [L35-37]: `def _shape(width, height)`
- **function `edit_request`** [L40-64]: `def edit_request(image, region, text, language_name='Hebrew', rtl=True)` - ``(crop_box, image_png, mask_png, prompt, size)`` for one sign region of the output page.
- **function `_png`** [L67-70]: `def _png(image)`
- **function `_usage`** [L73-83]: `def _usage(response)`
- **function `estimate_cost`** [L86-93]: `def estimate_cost(usage)`
- **class `SignEditor`** [L96-254] - Masked image edits with a cache and a spending ceiling. ``client`` has ``images.edit``.
- **method `SignEditor.__init__`** [L99-103]: `def __init__(self, state_dir, client, budget_usd=1.0, quality='medium', model=EDIT_MODEL)`
- **method `SignEditor.spent`** [L105-112]: `def spent(self)`
- **method `SignEditor._request`** [L114-142]: `def _request(self, region, crop_png, mask_png, prompt, size, purpose, quality=None)` - One cached masked edit; returns the result PNG bytes.
- **method `SignEditor.edit`** [L144-193]: `def edit(self, image, region, text, language_name='Hebrew', rtl=True, locate=None)` - Re-letter one sign of ``image`` in place; returns the method used ("redraw" or
- **method `SignEditor._precise`** [L196-226]: `def _precise(self, image, region, text, language_name, rtl, box, crop_png, size, quad)` - Masked edit limited to the located lettering polygon, high quality, a prompt insisting
- **method `SignEditor._clean_and_letter`** [L228-254]: `def _clean_and_letter(self, image, region, text, rtl, box, crop_png, size, quad)` - Fallback with a located quadrilateral: clean only the lettering polygon (locally on a
- **function `outside_change`** [L266-274]: `def outside_change(crop_png, result_png, mask_png)` - Mean grey difference between the crop and the model's result OUTSIDE the mask hole.
- **function `_paste`** [L277-285]: `def _paste(image, box, region, result_png)`
- **function `lettering_geometry`** [L288-328]: `def lettering_geometry(image, region)` - The original lettering of ``region`` as a slanted line of letters: centre, baseline angle
- **function `surface_is_light`** [L331-347]: `def surface_is_light(image, geometry, share=0.6)` - True when the surface right around the letters is mostly light (a plain sign or awning),
- **function `clean_locally`** [L350-365]: `def clean_locally(image, geometry)` - Paint the dark pixels of each letter (slightly grown) with the surface's light colour.
- **function `letters_mask`** [L368-377]: `def letters_mask(box, geometry, size)` - Model mask (transparent = may change) covering only the letters, grown a little.
- **function `letter_text`** [L380-396]: `def letter_text(image, geometry, text, rtl=True)` - Draw ``text`` along the measured baseline: comic font, letter height about the original,
- **function `quad_prompt`** [L411-416]: `def quad_prompt(image, region, source)` - Vision prompt asking where the sign's lettering lies, as a quadrilateral; the crop is the
- **function `parse_quad`** [L419-435]: `def parse_quad(text)` - Validator: four corners in 0..1000, a non-degenerate quadrilateral.
- **function `geometry_from_quad`** [L438-450]: `def geometry_from_quad(quad, box)` - Page-coordinate polygon and lettering geometry from a 0..1000 quad over ``box``.
- **function `_polygon_mask`** [L453-458]: `def _polygon_mask(size, polygon, grow=0)`
- **function `clean_polygon_locally`** [L461-486]: `def clean_polygon_locally(image, polygon, grow)` - Paint the dark pixels inside the lettering polygon with the surface's light colour. Returns
- **function `refine_geometry`** [L489-528]: `def refine_geometry(image, geometry)` - Snap a located (approximate) lettering quadrilateral to the letters themselves: with the
- **function `local_request`** [L534-553]: `def local_request(image, region, text, language_name='Hebrew', rtl=True)` - ``(box, crop_png, prompt, size)``: the lettering with a narrow margin, nothing more.
- **function `edge_change`** [L556-564]: `def edge_change(crop_png, result_png, band_share=0.06)` - Mean grey difference in the outer band of the crop (where the patch meets the page).
- **function `_paste_whole`** [L567-574]: `def _paste_whole(image, box, result_png)` - Paste the regenerated crop whole, fading into the page over its outer few pixels.
- **function `_ink_share`** [L577-579]: `def _ink_share(image, threshold=110)`
- **function `lettering_present`** [L582-590]: `def lettering_present(crop_png, result_png, keep=0.35)` - The regenerated crop still carries lettering: the ink in its centre is at least ``keep``
- **function `no_new_patch`** [L593-604]: `def no_new_patch(crop_png, result_png, limit=0.3)` - The edit did not paint a flat backing patch over the art: the share of near-white pixels

