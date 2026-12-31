# `scholarly_translation/comics/detect.py`

- Source: [scholarly_translation/comics/detect.py](../../../../../scholarly_translation/comics/detect.py)
- Kind: python
- Lines: 903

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
- `statistics` (lines 14, 481)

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
- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 82, import)
- [scholarly_translation/comics/typeset.py](typeset.py.md) (line 379, import)
- [scholarly_translation/comics/typeset.py](typeset.py.md) (line 449, import)
- [tests/comics/test_comic_chain.py](../../tests/comics/test_comic_chain.py.md) (line 5, import)
- [tests/comics/test_comic_detect.py](../../tests/comics/test_comic_detect.py.md) (line 6, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)

## Top-level constants

- `ART_CLUSTER_SHARE`
- `BALLOON_INK`
- `DETECT_VERSION`
- `GLYPH_FILL`
- `GLYPH_MAX`
- `LETTER_MAX`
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

- **function `_otsu`** [L39-56]: `def _otsu(histogram)`
- **function `_runs`** [L59-62]: `def _runs(mask)`
- **function `_label`** [L65-106]: `def _label(rows, eight)` - Connected components of row runs. Returns (run ids per row, {root: [x0, y0, x1, y1, area]}).
- **function `_union`** [L109-111]: `def _union(boxes)`
- **function `_group_lines`** [L114-127]: `def _group_lines(glyphs)` - Glyph boxes -> lines (lists) by vertical overlap, top to bottom.
- **function `_main_text`** [L130-150]: `def _main_text(glyphs)` - Glyphs of the text block: the fullest line plus lines close below/above it.
- **class `_Analysis`** [L153-304]
- **method `_Analysis.__init__`** [L154-178]: `def __init__(self, image)`
- **method `_Analysis.light_label`** [L181-187]: `def light_label(self, x, y)`
- **method `_Analysis.glyph_label`** [L189-200]: `def glyph_label(self, g)` - Light region around a glyph (majority of samples on a ring 3 px outside its box).
- **method `_Analysis.region_ok`** [L202-208]: `def region_ok(self, label, text=None)`
- **method `_Analysis.row_spans`** [L210-218]: `def row_spans(self, label)`
- **method `_Analysis.interior`** [L220-248]: `def interior(self, label, text, step)` - Sampled light spans of the region holding ``text`` (working-copy box); None if they do not.
- **method `_Analysis.orig_box`** [L251-260]: `def orig_box(self, box)` - Working-copy box -> original pixels, tightened to the ink (dark pixels within 2 px).
- **method `_Analysis.line_height`** [L262-270]: `def line_height(self, glyphs)`
- **method `_Analysis._median_colour`** [L272-278]: `def _median_colour(self, points)`
- **method `_Analysis.rgb`** [L281-284]: `def rgb(self)` decorators: @property
- **method `_Analysis.fill_colour`** [L286-292]: `def fill_colour(self, interior)`
- **method `_Analysis.ring_colour`** [L294-304]: `def ring_colour(self, box)`
- **function `_candidate`** [L307-310]: `def _candidate(an, glyphs, interior, background, confidence)`
- **function `_step`** [L313-314]: `def _step(an, glyphs)`
- **function `_row_clusters`** [L317-354]: `def _row_clusters(glyphs)` - Unassigned glyphs (sorted by their top) -> clusters of row-aligned glyphs (>= 3 in a row),
- **function `detect_candidates`** [L357-382]: `def detect_candidates(image)` - Text candidates of a page image, top to bottom then left to right.
- **function `_pitch`** [L385-392]: `def _pitch(glyphs)` - Median distance between lettering lines (1.5x the line height for a single line).
- **function `_lettering`** [L395-438]: `def _lettering(dark, box)` - ``(core, grow)``: glyph components of the lettering block in ``box`` (crop
- **function `_grow`** [L441-456]: `def _grow(core, parts, height)`
- **function `_letter_pitch`** [L459-474]: `def _letter_pitch(glyphs)` - Line pitch from the letters themselves: 1.5x the median height of the letter-sized
- **function `_words`** [L477-505]: `def _words(glyphs, offset)` - Word boxes (page coordinates) of the lettering: glyphs joined when they overlap
- **function `_letter_words`** [L508-514]: `def _letter_words(words, line_height)` - Words of letter height only: chains of outline strokes (a jagged balloon edge) are far
- **function `_light_runs`** [L517-518]: `def _light_runs(row_bytes)`
- **function `_free_space`** [L521-567]: `def _free_space(gray, bbox, line_height, light_level, letters=None)` - Interior rows: per sampled row, the light run around the lettering, inside a window
- **function `_shaped`** [L570-591]: `def _shaped(interior, lines, line_height)` - Interior rows narrowed to the SHAPE of the original lettering: each sampled row keeps
- **function `snap_region`** [L594-639]: `def snap_region(image, bbox)` - Candidate for a model-supplied lettering box (possibly loose or a little off): the
- **class `Balloons`** [L642-860] - The balloons of a page, measured from the drawing itself: closed areas between the drawn
- **method `Balloons.__init__`** [L647-662]: `def __init__(self, image)`
- **method `Balloons._divide`** [L664-690]: `def _divide(self, ink)` - The areas between the drawn lines of ``ink``, and the letters each of them holds.
- **method `Balloons._heavy`** [L692-726]: `def _heavy(self, small)` - ``[(box, mask)]`` per area: heavy letters well inside it, which ran together or into the
- **method `Balloons._around`** [L728-737]: `def _around(self, x0, y0, x1, y1)` - The area that a box (working pixels) lies in, judged by the points around it, or None.
- **method `Balloons._area`** [L739-747]: `def _area(self, x, y)` - The closed area at a point of the working copy; None on a line, for an area open to the
- **method `Balloons.holding`** [L749-752]: `def holding(self, box)` - ``{area: number of its letters in box}``.
- **method `Balloons.text_box`** [L754-762]: `def text_box(self, area, least=6)` - The lettering of an area no larger than a balloon or caption around it, else None.
- **method `Balloons.length`** [L764-768]: `def length(self, area)` - About how many letters the area holds, also when some of them touch.
- **method `Balloons.measure`** [L770-821]: `def measure(self, regions)` - Give every region of a balloon all the lettering that belongs to it: the letters in its
- **method `Balloons._apply`** [L823-860]: `def _apply(self, area, region, letters, shared)`
- **function `_size`** [L863-864]: `def _size(boxes)`
- **function `_covered`** [L867-870]: `def _covered(box, others)` - Share of ``box`` that ``others`` cover (their overlaps counted twice).
- **function `_within`** [L873-874]: `def _within(letters, box)`
- **function `_ring`** [L877-893]: `def _ring(gray, rgb, box, band)` - Pixels in a band around ``box``: median colour, median light colour, light share.
- **function `_flat`** [L896-903]: `def _flat(gray, box)`

