# `scholarly_translation/comics/model.py`

- Source: [scholarly_translation/comics/model.py](../../../../../scholarly_translation/comics/model.py)
- Kind: python
- Lines: 605

## Module docstring

> COMIC model stages (audit/contracts/comic_translation.md): prompts, strict validators,
> reconciliation and notebook merge for the three vision calls of a comic page
> (recognition, in-context translation, shorten). Pure: the only I/O is reading the
> runtime prompt files; calls are made by ``comic_pipeline`` through the controlled
> chapter-pipeline path.

## Imports

### Internal (repo files)

- `from . import records` -> [scholarly_translation/comics/records.py](records.py.md) (line 17, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 18, via relative)
- `from ..models.adapter import ImagePrompt` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 19, via relative)

### External (third-party)

- `PIL` (lines 15)

### Standard library

- `__future__` (lines 7)
- `copy` (lines 9)
- `io` (lines 10)
- `json` (lines 11)
- `pathlib` (lines 13)
- `re` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 35, import)
- [scholarly_translation/comics/review.py](review.py.md) (line 22, import)
- [scholarly_translation/comics/review.py](review.py.md) (line 24, import)
- [scholarly_translation/comics/service.py](service.py.md) (line 18, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)
- [tests/comics/test_comic_model.py](../../tests/comics/test_comic_model.py.md) (line 11, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 644, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 698, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 9, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 98, import)

## Top-level constants

- `LABEL_FONT`
- `LANGUAGE_NAMES`
- `MARKED_LONG_EDGE`
- `PLACEMENT_PROMPT`
- `PLACEMENT_VERSION`
- `PREVIOUS_SUMMARIES`
- `PROMPT_DIR`
- `RECOGNITION_PROMPT`
- `RECOGNITION_VERSION`
- `RIGHT_TO_LEFT_SOURCES`
- `SHORTEN_PROMPT`
- `SHORTEN_VERSION`
- `SHORT_WORD_LETTERS`
- `SOURCE_HEBREW_LIMIT`
- `TARGET_SCRIPT_MIN`
- `TRANSLATION_PROMPT`
- `TRANSLATION_VERSION`
- `_FENCE_RE`
- `_HEBREW_RE`

## Classes and functions

- **class `ComicModelError(ValueError)`** [L43-44] - A model answer does not match the strict contract.
- **function `_fail`** [L47-48]: `def _fail(message)`
- **function `_font`** [L53-57]: `def _font(size)`
- **function `marked_page_image`** [L60-87]: `def marked_page_image(image, candidates, labels=None)` - JPEG bytes of the page (long edge <= MARKED_LONG_EDGE) with every candidate bbox framed
- **function `_template`** [L92-96]: `def _template(path, target_code=None)`
- **function `_fill`** [L99-102]: `def _fill(text, **values)`
- **function `_json`** [L105-106]: `def _json(value)`
- **function `_character_lines`** [L109-118]: `def _character_lines(notebook, with_target)`
- **function `reads_right_to_left`** [L121-124]: `def reads_right_to_left(source_language, right_to_left=None)` - The comic's reading direction: as the user said, else by its language (a manga that was already
- **function `recognition_prompt`** [L127-138]: `def recognition_prompt(image, candidates, source_language, notebook, right_to_left=None)` - Vision prompt for the recognition call: the page with numbered candidate marks.
- **function `_object`** [L143-161]: `def _object(raw_text, what)`
- **function `_hebrew_share`** [L164-166]: `def _hebrew_share(text)`
- **function `_gender`** [L169-175]: `def _gender(entry, key, where)`
- **function `_int`** [L178-179]: `def _int(value)`
- **function `_norm_box`** [L182-191]: `def _norm_box(box, where)`
- **function `parse_recognition`** [L194-274]: `def parse_recognition(text, mark_count)` - Validator for the recognition answer. Returns ``{"regions", "summary", "characters"}``.
- **function `_pixel_box`** [L279-284]: `def _pixel_box(box, width, height)`
- **function `_near`** [L287-292]: `def _near(box, model_box)` - A mark joins a model box only when it touches the box grown by half its size: a mark
- **function `_area`** [L295-296]: `def _area(box)`
- **function `reconcile`** [L299-355]: `def reconcile(page, image, candidates, parsed, snap)` - Regions of a page from a validated recognition answer.
- **function `_region_rows`** [L360-365]: `def _region_rows(regions, capacities)`
- **function `_term_lines`** [L368-370]: `def _term_lines(notebook)`
- **function `_panel_lines`** [L373-375]: `def _panel_lines(page)`
- **function `_dialogue_lines`** [L378-383]: `def _dialogue_lines(previous_dialogue)`
- **function `translation_prompt`** [L386-406]: `def translation_prompt(image, page, notebook, previous_summaries, source_language, target_code, capacities, previous_dialogue=None)` - Vision prompt for the translation call of one page: the page, its panel descriptions,
- **function `_clean_text`** [L409-412]: `def _clean_text(value, where)`
- **function `_check_script`** [L415-425]: `def _check_script(text, target_code, where)` - Target-script check: the letters of a translation must be mostly in the target script.
- **function `_translations`** [L428-459]: `def _translations(data, ids, target_code, kinds, with_note, sources=None)`
- **function `parse_translation`** [L462-497]: `def parse_translation(text, region_ids, target_code, kinds=None, sources=None)` - Validator for the translation answer: every id exactly once, no extras, non-empty text
- **function `placement_prompt`** [L500-505]: `def placement_prompt(image, page)` - Vision prompt checking that each region's frame encloses its own lettering.
- **function `parse_placement`** [L508-527]: `def parse_placement(text, numbers)` - Validator: every number once; a wrong placement carries a corrected 0..1000 box.
- **function `shorten_prompt`** [L530-542]: `def shorten_prompt(image, page, overflowing, target_code)` - Vision prompt asking for shorter translations of the ``overflowing`` regions.
- **function `parse_shorten`** [L545-556]: `def parse_shorten(text, ids, target_code, current=None, kinds=None, sources=None)` - Validator for the shorten answer: exactly ``ids``, non-empty target-script text; when
- **function `merge_notebook`** [L561-605]: `def merge_notebook(notebook, updates)` - Notebook with ``updates`` merged in, and the warnings. Earlier decisions win: an update

