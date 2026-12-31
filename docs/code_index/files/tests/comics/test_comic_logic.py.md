# `tests/comics/test_comic_logic.py`

- Source: [tests/comics/test_comic_logic.py](../../../../../tests/comics/test_comic_logic.py)
- Kind: python
- Lines: 410

## Module docstring

> COMICS-LOGIC (audit/contracts/comics_screen.md): one test per defect found on real pages, and
> the incremental run of the comics screen. Offline: fake adapters, drawn pages.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import detect, model, pipeline, records, review, typeset` -> [scholarly_translation/comics/detect.py](../../scholarly_translation/comics/detect.py.md), [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md), [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md), [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md), [scholarly_translation/comics/review.py](../../scholarly_translation/comics/review.py.md), [scholarly_translation/comics/typeset.py](../../scholarly_translation/comics/typeset.py.md) (line 13, via unique basename)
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
- **function `drawn_page`** [L25-34]: `def drawn_page(*balloons, size=(900, 700))` - White page with ``(ellipse box, text position, lines)`` balloons in a comic's capitals.
- **function `snapped`** [L37-41]: `def snapped(image, box, source, **extra)`
- **function `ink`** [L44-45]: `def ink(image, box)`
- **class `BalloonTests(unittest.TestCase)`** [L48-121]
- **method `BalloonTests.measured`** [L51-54]: `def measured(self, image, *regions)`
- **test `BalloonTests.test_the_whole_text_of_a_balloon_is_erased_when_the_model_boxed_a_part_of_it`** [L56-63]: `def test_the_whole_text_of_a_balloon_is_erased_when_the_model_boxed_a_part_of_it(self)`
- **test `BalloonTests.test_drawn_marks_near_a_text_with_no_closed_balloon_stay`** [L65-73]: `def test_drawn_marks_near_a_text_with_no_closed_balloon_stay(self)`
- **test `BalloonTests.test_one_text_read_over_two_balloons_is_shared_between_them`** [L75-85]: `def test_one_text_read_over_two_balloons_is_shared_between_them(self)`
- **test `BalloonTests.test_a_cry_in_a_balloon_of_its_own_is_balloon_text_and_a_sound_on_the_page_is_not`** [L87-93]: `def test_a_cry_in_a_balloon_of_its_own_is_balloon_text_and_a_sound_on_the_page_is_not(self)`
- **test `BalloonTests.test_a_caption_does_not_cover_the_text_of_a_balloon`** [L95-105]: `def test_a_caption_does_not_cover_the_text_of_a_balloon(self)`
- **test `BalloonTests.test_a_shorter_text_that_only_cuts_a_word_is_not_used`** [L107-110]: `def test_a_shorter_text_that_only_cuts_a_word_is_not_used(self)`
- **test `BalloonTests.test_a_kanji_given_back_untranslated_stays_as_drawn`** [L112-118]: `def test_a_kanji_given_back_untranslated_stays_as_drawn(self)`
- **test `BalloonTests.test_a_glyph_the_font_lacks_is_written_out`** [L120-121]: `def test_a_glyph_the_font_lacks_is_written_out(self)`
- **class `DetectionTests(unittest.TestCase)`** [L124-143]
- **test `DetectionTests.test_a_screentone_page_is_read_in_seconds`** [L125-133]: `def test_a_screentone_page_is_read_in_seconds(self)`
- **test `DetectionTests.test_dots_do_not_hide_the_letters`** [L135-143]: `def test_dots_do_not_hide_the_letters(self)`
- **class `RegionTests(unittest.TestCase)`** [L146-175]
- **test `RegionTests.test_a_small_balloon_inside_a_captions_box_keeps_its_words`** [L147-153]: `def test_a_small_balloon_inside_a_captions_box_keeps_its_words(self)`
- **test `RegionTests.test_wordless_lettering_is_neither_translated_nor_reviewed`** [L155-161]: `def test_wordless_lettering_is_neither_translated_nor_reviewed(self)`
- **test `RegionTests.test_small_punctuation_near_the_words_is_erased`** [L163-175]: `def test_small_punctuation_near_the_words_is_erased(self)`
- **function `letters`** [L178-181]: `def letters(draw, *boxes)` - Letters of a manga column: a frame with a stroke in it for each box.
- **class `MangaTests(unittest.TestCase)`** [L184-246] - Defects found on real Japanese pages: lettering in columns, strokes of very uneven size.
- **method `MangaTests.balloon`** [L187-191]: `def balloon(self)`
- **method `MangaTests.dark`** [L193-194]: `def dark(self, image, box)`
- **test `MangaTests.test_a_letter_of_flat_strokes_is_lettering_and_a_speck_is_not`** [L196-198]: `def test_a_letter_of_flat_strokes_is_lettering_and_a_speck_is_not(self)`
- **test `MangaTests.test_shading_in_the_box_does_not_hide_the_letters`** [L200-208]: `def test_shading_in_the_box_does_not_hide_the_letters(self)`
- **test `MangaTests.test_a_tall_letter_in_the_next_column_belongs_to_the_text`** [L210-219]: `def test_a_tall_letter_in_the_next_column_belongs_to_the_text(self)`
- **test `MangaTests.test_the_column_goes_on_past_a_letter_of_small_strokes`** [L221-228]: `def test_the_column_goes_on_past_a_letter_of_small_strokes(self)`
- **test `MangaTests.test_dots_and_a_dash_after_a_word_go_and_the_shading_outside_stays`** [L230-246]: `def test_dots_and_a_dash_after_a_word_go_and_the_shading_outside_stays(self)`
- **class `RenderTests(unittest.TestCase)`** [L249-284]
- **method `RenderTests.page`** [L250-255]: `def page(self)`
- **method `RenderTests.render`** [L257-259]: `def render(self, item, editor=None)`
- **test `RenderTests.test_a_sound_effect_whose_edit_failed_is_readable`** [L261-267]: `def test_a_sound_effect_whose_edit_failed_is_readable(self)`
- **test `RenderTests.test_lettering_left_as_drawn_is_readable_on_a_mirrored_page`** [L269-271]: `def test_lettering_left_as_drawn_is_readable_on_a_mirrored_page(self)`
- **test `RenderTests.test_no_patch_where_it_would_show`** [L273-277]: `def test_no_patch_where_it_would_show(self)`
- **test `RenderTests.test_a_japanese_footnote_gives_the_meaning`** [L279-284]: `def test_a_japanese_footnote_gives_the_meaning(self)`
- **class `ShortenTests(ConfiguredTests)`** [L287-305]
- **test `ShortenTests.test_a_rewrite_that_loses_the_line_is_refused`** [L289-305]: `def test_a_rewrite_that_loses_the_line_is_refused(self)`
- **class `IncrementalTests(ConfiguredTests)`** [L308-397] - Four pages; a finished page is saved and never made (or paid for) again.
- **method `IncrementalTests.setUp`** [L311-314]: `def setUp(self)`
- **method `IncrementalTests.go`** [L316-319]: `def go(self, model, budget_usd=5.0, **extra)`
- **test `IncrementalTests.test_one_failed_page_is_repeated_alone`** [L321-336]: `def test_one_failed_page_is_repeated_alone(self)`
- **test `IncrementalTests.test_pause_and_resume_repeat_no_call`** [L338-346]: `def test_pause_and_resume_repeat_no_call(self)`
- **test `IncrementalTests.test_stop_while_the_next_page_is_read_pays_for_it_once`** [L348-354]: `def test_stop_while_the_next_page_is_read_pays_for_it_once(self)`
- **test `IncrementalTests.test_the_next_page_is_read_while_this_one_is_translated`** [L356-371]: `def test_the_next_page_is_read_while_this_one_is_translated(self)`
- **test `IncrementalTests.test_a_failure_does_not_drop_the_call_of_the_page_being_read`** [L373-390]: `def test_a_failure_does_not_drop_the_call_of_the_page_being_read(self)` - A translation that raises while the next page is read must not declare that call lost.
- **test `IncrementalTests.test_the_budget_ends_the_run_and_a_higher_one_goes_on`** [L392-397]: `def test_the_budget_ends_the_run_and_a_higher_one_goes_on(self)`
- **function `load_tests`** [L400-406]: `def load_tests(loader, tests, pattern)` - The classes built on ConfiguredTests add tests; those they inherit run in its own module.

