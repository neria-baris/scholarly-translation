# `scholarly_translation/comics/detect.py`

- Source: [scholarly_translation/comics/detect.py](../../../../../scholarly_translation/comics/detect.py)
- Kind: python
- Lines: 657

## Module docstring

> COMIC-A local text/balloon detection (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- none

### External (third-party)

- `PIL` (lines 18)

### Standard library

- `__future__` (lines 10)
- `bisect` (lines 15)
- `collections` (lines 16)
- `math` (lines 12)
- `re` (lines 13)
- `statistics` (lines 14, 472)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/edit.py](edit.py.md) (line 306, import)
- [scholarly_translation/comics/edit.py](edit.py.md) (line 506, import)
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 78, import)
- [scholarly_translation/comics/typeset.py](typeset.py.md) (line 379, import)
- [scholarly_translation/comics/typeset.py](typeset.py.md) (line 409, import)
- [tests/comics/test_comic_chain.py](../../tests/comics/test_comic_chain.py.md) (line 5, import)
- [tests/comics/test_comic_detect.py](../../tests/comics/test_comic_detect.py.md) (line 6, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)

## Top-level constants

- `ART_CLUSTER_SHARE`
- `DETECT_VERSION`
- `GLYPH_FILL`
- `GLYPH_MAX`
- `LIGHT`
- `MAX_DARK`
- `REGION_SHARE`
- `REGION_TEXT_RATIO`
- `RING_BALLOON`
- `RING_LIGHT`
- `SNAP_DARK`
- `SNAP_MARGIN`
- `TAIL_WIDTH`
- `WORK_EDGE`
- `_RUN`

## Classes and functions

- **function `_otsu`** [L37-50]: `def _otsu(histogram)`
- **function `_runs`** [L53-56]: `def _runs(mask)`
- **function `_label`** [L59-100]: `def _label(rows, eight)` - Connected components of row runs. Returns (run ids per row, {root: [x0, y0, x1, y1, area]}).
- **function `_union`** [L103-105]: `def _union(boxes)`
- **function `_group_lines`** [L108-121]: `def _group_lines(glyphs)` - Glyph boxes -> lines (lists) by vertical overlap, top to bottom.
- **function `_main_text`** [L124-144]: `def _main_text(glyphs)` - Glyphs of the text block: the fullest line plus lines close below/above it.
- **class `_Analysis`** [L147-298]
- **method `_Analysis.__init__`** [L148-172]: `def __init__(self, image)`
- **method `_Analysis.light_label`** [L175-181]: `def light_label(self, x, y)`
- **method `_Analysis.glyph_label`** [L183-194]: `def glyph_label(self, g)` - Light region around a glyph (majority of samples on a ring 3 px outside its box).
- **method `_Analysis.region_ok`** [L196-202]: `def region_ok(self, label, text=None)`
- **method `_Analysis.row_spans`** [L204-212]: `def row_spans(self, label)`
- **method `_Analysis.interior`** [L214-242]: `def interior(self, label, text, step)` - Sampled light spans of the region holding ``text`` (working-copy box); None if they do not.
- **method `_Analysis.orig_box`** [L245-254]: `def orig_box(self, box)` - Working-copy box -> original pixels, tightened to the ink (dark pixels within 2 px).
- **method `_Analysis.line_height`** [L256-264]: `def line_height(self, glyphs)`
- **method `_Analysis._median_colour`** [L266-272]: `def _median_colour(self, points)`
- **method `_Analysis.rgb`** [L275-278]: `def rgb(self)` decorators: @property
- **method `_Analysis.fill_colour`** [L280-286]: `def fill_colour(self, interior)`
- **method `_Analysis.ring_colour`** [L288-298]: `def ring_colour(self, box)`
- **function `_candidate`** [L301-304]: `def _candidate(an, glyphs, interior, background, confidence)`
- **function `_step`** [L307-308]: `def _step(an, glyphs)`
- **function `_row_clusters`** [L311-348]: `def _row_clusters(glyphs)` - Unassigned glyphs (sorted by their top) -> clusters of row-aligned glyphs (>= 3 in a row),
- **function `detect_candidates`** [L351-376]: `def detect_candidates(image)` - Text candidates of a page image, top to bottom then left to right.
- **function `_pitch`** [L379-386]: `def _pitch(glyphs)` - Median distance between lettering lines (1.5x the line height for a single line).
- **function `_lettering`** [L389-429]: `def _lettering(dark, box)` - ``(core, grow)``: glyph components of the lettering block in ``box`` (crop
- **function `_grow`** [L432-447]: `def _grow(core, parts, height)`
- **function `_letter_pitch`** [L450-465]: `def _letter_pitch(glyphs)` - Line pitch from the letters themselves: 1.5x the median height of the letter-sized
- **function `_words`** [L468-496]: `def _words(glyphs, offset)` - Word boxes (page coordinates) of the lettering: glyphs joined when they overlap
- **function `_letter_words`** [L499-503]: `def _letter_words(words, line_height)` - Words of letter height only: chains of outline strokes (a jagged balloon edge) are far
- **function `_light_runs`** [L506-507]: `def _light_runs(row_bytes)`
- **function `_free_space`** [L510-556]: `def _free_space(gray, bbox, line_height, light_level, letters=None)` - Interior rows: per sampled row, the light run around the lettering, inside a window
- **function `_shaped`** [L559-580]: `def _shaped(interior, lines, line_height)` - Interior rows narrowed to the SHAPE of the original lettering: each sampled row keeps
- **function `snap_region`** [L583-628]: `def snap_region(image, bbox)` - Candidate for a model-supplied lettering box (possibly loose or a little off): the
- **function `_ring`** [L631-647]: `def _ring(gray, rgb, box, band)` - Pixels in a band around ``box``: median colour, median light colour, light share.
- **function `_flat`** [L650-657]: `def _flat(gray, box)`

