# `tests/comics/test_comic_typeset.py`

- Source: [tests/comics/test_comic_typeset.py](../../../../../tests/comics/test_comic_typeset.py)
- Kind: python
- Lines: 238

## Module docstring

> COMIC-B acceptance tests (audit/contracts/comic_translation.md), offline.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 7, via unique basename)
- `from scholarly_translation.comics import typeset` -> [scholarly_translation/comics/typeset.py](../../scholarly_translation/comics/typeset.py.md) (line 8, via unique basename)

### External (third-party)

- `PIL` (lines 5, 132, 231)
- `tests` (lines 9)

### Standard library

- `unittest` (lines 2, 3)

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

- `HEBREW`
- `STEP`

## Classes and functions

- **function `_interior`** [L15-28]: `def _interior(truth, inset=6)` - Interior rows from the fixture's balloon geometry (detection is another task).
- **function `_region`** [L31-36]: `def _region(truth, number=1, interior=True, text=None)`
- **class `TypesetTests(unittest.TestCase)`** [L39-222]
- **method `TypesetTests.setUpClass`** [L41-47]: `def setUpClass(cls)` decorators: @classmethod
- **method `TypesetTests.assert_in_spans`** [L49-56]: `def assert_in_spans(self, region, layout)`
- **test `TypesetTests.test_fonts_and_min_size`** [L58-62]: `def test_fonts_and_min_size(self)`
- **test `TypesetTests.test_bubble_lines_inside_ellipse_and_spans`** [L64-73]: `def test_bubble_lines_inside_ellipse_and_spans(self)`
- **test `TypesetTests.test_short_text_larger_than_long_and_size_cap`** [L75-85]: `def test_short_text_larger_than_long_and_size_cap(self)`
- **test `TypesetTests.test_overflow_reported_at_min_size`** [L87-93]: `def test_overflow_reported_at_min_size(self)`
- **test `TypesetTests.test_long_word_is_split_only_when_needed`** [L95-102]: `def test_long_word_is_split_only_when_needed(self)`
- **test `TypesetTests.test_hebrew_uses_visual_order`** [L104-119]: `def test_hebrew_uses_visual_order(self)`
- **test `TypesetTests.test_render_erases_source_and_keeps_outside`** [L121-145]: `def test_render_erases_source_and_keeps_outside(self)`
- **test `TypesetTests.test_balloon_outline_untouched`** [L147-155]: `def test_balloon_outline_untouched(self)`
- **test `TypesetTests.test_lettering_erased_even_without_a_translation`** [L157-166]: `def test_lettering_erased_even_without_a_translation(self)`
- **test `TypesetTests.test_box_style_on_art`** [L168-183]: `def test_box_style_on_art(self)`
- **test `TypesetTests.test_subtitle_keeps_art`** [L185-197]: `def test_subtitle_keeps_art(self)`
- **test `TypesetTests.test_caption_without_interior`** [L199-204]: `def test_caption_without_interior(self)`
- **test `TypesetTests.test_capacity_grows_with_balloon`** [L206-210]: `def test_capacity_grows_with_balloon(self)`
- **test `TypesetTests.test_deterministic_and_valid`** [L212-222]: `def test_deterministic_and_valid(self)`
- **class `TrimToInkTests(unittest.TestCase)`** [L229-238]
- **test `TrimToInkTests.test_a_line_between_samples_cuts_the_area`** [L230-238]: `def test_a_line_between_samples_cuts_the_area(self)`

