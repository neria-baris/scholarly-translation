# `tests/comics/test_comic_logic.py`

- Source: [tests/comics/test_comic_logic.py](../../../../../tests/comics/test_comic_logic.py)
- Kind: python
- Lines: 240

## Module docstring

> COMICS-LOGIC (audit/contracts/comics_screen.md): one test per defect found on real pages, and
> the incremental run of the comics screen. Offline: fake adapters, drawn pages.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import detect, pipeline, records, review, typeset` -> [scholarly_translation/comics/detect.py](../../scholarly_translation/comics/detect.py.md), [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md), [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md), [scholarly_translation/comics/review.py](../../scholarly_translation/comics/review.py.md), [scholarly_translation/comics/typeset.py](../../scholarly_translation/comics/typeset.py.md) (line 13, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 14, via unique basename)

### External (third-party)

- `PIL` (lines 11)
- `tests` (lines 15, 16)

### Standard library

- `__future__` (lines 3)
- `json` (lines 5)
- `threading` (lines 6)
- `time` (lines 7)
- `unittest` (lines 8, 9)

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

- none

## Classes and functions

- **function `region`** [L19-22]: `def region(bbox, source='HOLA', **extra)`
- **class `DetectionTests(unittest.TestCase)`** [L25-44]
- **test `DetectionTests.test_a_screentone_page_is_read_in_seconds`** [L26-34]: `def test_a_screentone_page_is_read_in_seconds(self)`
- **test `DetectionTests.test_dots_do_not_hide_the_letters`** [L36-44]: `def test_dots_do_not_hide_the_letters(self)`
- **class `RegionTests(unittest.TestCase)`** [L47-76]
- **test `RegionTests.test_a_small_balloon_inside_a_captions_box_keeps_its_words`** [L48-54]: `def test_a_small_balloon_inside_a_captions_box_keeps_its_words(self)`
- **test `RegionTests.test_wordless_lettering_is_neither_translated_nor_reviewed`** [L56-62]: `def test_wordless_lettering_is_neither_translated_nor_reviewed(self)`
- **test `RegionTests.test_small_punctuation_near_the_words_is_erased`** [L64-76]: `def test_small_punctuation_near_the_words_is_erased(self)`
- **class `RenderTests(unittest.TestCase)`** [L79-114]
- **method `RenderTests.page`** [L80-85]: `def page(self)`
- **method `RenderTests.render`** [L87-89]: `def render(self, item, editor=None)`
- **test `RenderTests.test_a_sound_effect_whose_edit_failed_is_readable`** [L91-97]: `def test_a_sound_effect_whose_edit_failed_is_readable(self)`
- **test `RenderTests.test_lettering_left_as_drawn_is_readable_on_a_mirrored_page`** [L99-101]: `def test_lettering_left_as_drawn_is_readable_on_a_mirrored_page(self)`
- **test `RenderTests.test_no_patch_where_it_would_show`** [L103-107]: `def test_no_patch_where_it_would_show(self)`
- **test `RenderTests.test_a_japanese_footnote_gives_the_meaning`** [L109-114]: `def test_a_japanese_footnote_gives_the_meaning(self)`
- **class `ShortenTests(ConfiguredTests)`** [L117-135]
- **test `ShortenTests.test_a_rewrite_that_loses_the_line_is_refused`** [L119-135]: `def test_a_rewrite_that_loses_the_line_is_refused(self)`
- **class `IncrementalTests(ConfiguredTests)`** [L138-227] - Four pages; a finished page is saved and never made (or paid for) again.
- **method `IncrementalTests.setUp`** [L141-144]: `def setUp(self)`
- **method `IncrementalTests.go`** [L146-149]: `def go(self, model, budget_usd=5.0, **extra)`
- **test `IncrementalTests.test_one_failed_page_is_repeated_alone`** [L151-166]: `def test_one_failed_page_is_repeated_alone(self)`
- **test `IncrementalTests.test_pause_and_resume_repeat_no_call`** [L168-176]: `def test_pause_and_resume_repeat_no_call(self)`
- **test `IncrementalTests.test_stop_while_the_next_page_is_read_pays_for_it_once`** [L178-184]: `def test_stop_while_the_next_page_is_read_pays_for_it_once(self)`
- **test `IncrementalTests.test_the_next_page_is_read_while_this_one_is_translated`** [L186-201]: `def test_the_next_page_is_read_while_this_one_is_translated(self)`
- **test `IncrementalTests.test_a_failure_does_not_drop_the_call_of_the_page_being_read`** [L203-220]: `def test_a_failure_does_not_drop_the_call_of_the_page_being_read(self)` - A translation that raises while the next page is read must not declare that call lost.
- **test `IncrementalTests.test_the_budget_ends_the_run_and_a_higher_one_goes_on`** [L222-227]: `def test_the_budget_ends_the_run_and_a_higher_one_goes_on(self)`
- **function `load_tests`** [L230-236]: `def load_tests(loader, tests, pattern)` - The classes built on ConfiguredTests add tests; those they inherit run in its own module.

