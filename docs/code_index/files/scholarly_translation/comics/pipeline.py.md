# `scholarly_translation/comics/pipeline.py`

- Source: [scholarly_translation/comics/pipeline.py](../../../../../scholarly_translation/comics/pipeline.py)
- Kind: python
- Lines: 1642

## Module docstring

> COMIC pipeline and CLI (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- `from ..translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 34, via relative)
- `from . import model` -> [scholarly_translation/comics/model.py](model.py.md) (line 35, via relative)
- `from . import review` -> [scholarly_translation/comics/review.py](review.py.md) (line 36, via relative)
- `from . import edit` -> [scholarly_translation/comics/edit.py](edit.py.md) (line 37, via relative)
- `from ..app_paths import atomic_write_text` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 38, via relative)
- `from ..budget.reasoning_budget import review_reasoning_headroom` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 39, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 40, via relative)
- `from . import records` -> [scholarly_translation/comics/records.py](records.py.md) (line 41, via relative)
- `from ..translate.job_blocks import AUTO_ACCEPT_BELOW_USD, AUTO_ACCEPT_MAX_STREAK, AUTO_RETRY_DELAYS` -> [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 42, via relative)
- `from ..models.adapter import OpenAIConfigurationError, TextGenerationResult, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 43, via relative)
- `from ..models.config import ModelConfigError, ModelConfiguration, load_model_configuration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 44, via relative)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 45, via relative)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 46, via relative)
- `from ..core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 47, via relative)
- `from . import detect` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 82, via relative) (inside a function)
- `from . import typeset` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 83, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 257, via relative) (inside a function)
- `from . import typeset` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 722, via relative) (inside a function)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 723, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 1546, via relative) (inside a function)
- `from ..models.settings import ModelSettingsError, build_configuration` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 1568, via relative) (inside a function)

### External (third-party)

- `PIL` (lines 32, 721)
- `openai` (lines 1543)
- `pypdfium2` (lines 175)

### Standard library

- `__future__` (lines 13)
- `argparse` (lines 15)
- `concurrent` (lines 28)
- `contextlib` (lines 16)
- `copy` (lines 17)
- `hashlib` (lines 18)
- `html` (lines 19)
- `io` (lines 20)
- `json` (lines 21)
- `os` (lines 22)
- `pathlib` (lines 29)
- `re` (lines 23)
- `sys` (lines 24)
- `threading` (lines 25)
- `time` (lines 26)
- `types` (lines 30)
- `zipfile` (lines 27)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/service.py](service.py.md) (line 17, import)
- [tests/comics/test_comic_edit.py](../../tests/comics/test_comic_edit.py.md) (line 176, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 20, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 98, import)
- [tests/comics/test_comic_service.py](../../tests/comics/test_comic_service.py.md) (line 20, import)

## Top-level constants

- `DEFAULT_OUTPUT_TOKENS`
- `IMAGE_SUFFIXES`
- `LOCATE_STAGE`
- `MAX_CALLS`
- `MAX_MEMBER_BYTES`
- `MOCK_CONFIG`
- `MOCK_MODEL`
- `MOCK_SHORTENED`
- `MOCK_TRANSLATION`
- `PDF_RENDER_SCALE`
- `PLACEMENT_STAGE`
- `PROSE_PAGE_CHARS`
- `READING_STAGES`
- `SHORTEN_LEAST`
- `_FATAL`
- `_PDFIUM`

## Classes and functions

- **class `ComicPipelineError(Exception)`** [L74-75] - User-facing reason why a comic cannot be processed.
- **function `default_stages`** [L80-89]: `def default_stages()` - The real detection and typesetting modules (imported when first needed).
- **function `natural_key`** [L94-95]: `def natural_key(name)`
- **function `parse_pages`** [L98-117]: `def parse_pages(spec, total=None)` - ``"1-5,8"`` -> sorted set of 1-based page numbers (None = all pages).
- **function `_decode_image`** [L120-131]: `def _decode_image(raw)`
- **function `_png_bytes`** [L134-137]: `def _png_bytes(image)`
- **function `_safe_member`** [L140-146]: `def _safe_member(name)`
- **function `open_input`** [L149-194]: `def open_input(path, stack)` - List of ``(name, load)`` pages of ``path`` in natural order; ``load()`` returns
- **function `_from_file`** [L197-198]: `def _from_file(path)`
- **function `_from_bytes`** [L201-202]: `def _from_bytes(raw)`
- **class `MockComicAdapter`** [L207-240] - No network: valid JSON derived from the request. Recognition answers one region per mark
- **method `MockComicAdapter.__init__`** [L211-212]: `def __init__(self)`
- **method `MockComicAdapter.generate`** [L214-240]: `def generate(self, prompt_text, model)`
- **function `_mock_adapter_factory`** [L243-245]: `def _mock_adapter_factory()`
- **function `_configured_adapter_factory`** [L248-273]: `def _configured_adapter_factory()` - Real provider adapters the way the web UI builds them: the key comes from the provider's
- **class `_Context`** [L278-449]
- **method `_Context.__init__`** [L279-293]: `def __init__(self, job_id, configuration, store, journal, budget_usd, adapter_factory, sleep, review=False, review_unit='page', recheck=True)`
- **method `_Context.reading_ahead`** [L296-302]: `def reading_ahead(self)` decorators: @contextlib.contextmanager - This run's context for the thread that reads the next page: its own connections (sqlite's
- **method `_Context.spent`** [L304-309]: `def spent(self)`
- **method `_Context.release_stop`** [L311-325]: `def release_stop(self, base)` - The user's standing rule for a failed provider call: while this failure row has cost less
- **method `_Context.recover_lost`** [L327-343]: `def recover_lost(self)` - A run that was killed, or an adapter that raised, leaves a call without an outcome, which
- **method `_Context._steps`** [L345-349]: `def _steps(self, stage, cap, role)` - ``(row, dependencies)`` of the journaled steps of one stage, output limit and model.
- **method `_Context._larger_cap`** [L351-356]: `def _larger_cap(self, prompt, role, cap, wanted)` - ``cap`` raised towards ``wanted`` within the model's and the task's limits, when the
- **method `_Context._first_cap`** [L358-372]: `def _first_cap(self, stage, prompt, dependencies, wanted_cap, role)` - The first attempt's output limit, with room for the model's reasoning (it counts as output).
- **method `_Context._was_truncated`** [L374-376]: `def _was_truncated(self, stage, cap, role, deps)`
- **method `_Context.call`** [L378-384]: `def call(self, *arguments, **options)` - ``_call``; with a page-ahead reader at work, the other thread's open call is only running.
- **method `_Context._call`** [L386-449]: `def _call(self, stage, prompt, validator, dependencies, wanted_cap, role=ROLE)` - One controlled call with the automatic retry rule: a failed, truncated or invalid answer
- **function `_cap`** [L452-453]: `def _cap(base, count, each)`
- **function `check_placement`** [L458-490]: `def check_placement(ctx, stages, page, image, base_deps)` - One vision call per page: does each region's frame enclose its own lettering? A region
- **function `drop_duplicate_boxes`** [L493-503]: `def drop_duplicate_boxes(page, limit=0.5)` - A region whose box almost coincides with an earlier region's (the recogniser placed two
- **function `_iou`** [L506-511]: `def _iou(a, b)`
- **function `apply_kinds`** [L514-519]: `def apply_kinds(regions)` - Lettering on an object (kind sign) is set on a backing patch, never as a balloon: the
- **function `resolve_shared_words`** [L522-580]: `def resolve_shared_words(regions)` - A word claimed by several regions (a region's lettering grew into a neighbour's) belongs
- **function `separate_regions`** [L583-621]: `def separate_regions(regions, gap=4, key='interior')` - Split the space between neighbouring regions by their actual lettering: a point of a
- **function `_gap_y`** [L624-625]: `def _gap_y(box, y)`
- **function `_by_height`** [L628-629]: `def _by_height(boxes, y)`
- **function `_dist`** [L632-640]: `def _dist(boxes, x)` - Distance from ``x`` on a row to the nearest of its boxes (``_by_height``: nearest rows first).
- **function `make_room`** [L643-649]: `def make_room(regions)` - ``room``: the whole balloon area, kept off the neighbours, for text that does not fit
- **function `should_mirror`** [L652-661]: `def should_mirror(mirror, source_language, target_code)` - ``auto``: mirror the page when a left-to-right comic is translated into a right-to-left
- **function `_fit_region`** [L664-679]: `def _fit_region(stages, region, font, rtl, size, mirror=False)` - Layout in output-page coordinates: on a mirrored page it is fitted to the mirrored region.
- **function `is_art_text`** [L682-686]: `def is_art_text(region)` - Lettering that belongs to the artwork rather than to a plain balloon or caption: sound
- **function `leave_wordless`** [L689-695]: `def leave_wordless(regions)` - Lettering without a word ("?!", "100", a script the artist invented) stays as drawn: it is
- **function `_paste_unflipped`** [L698-714]: `def _paste_unflipped(base, image, region)` - The region's lettering of ``image`` put back readable on the mirrored page ``base``, where
- **function `draw_footnotes`** [L717-772]: `def draw_footnotes(image, notes, pack=None)` - Translator's footnotes for scene lettering kept in the original: a numbered marker beside
- **function `_render`** [L775-830]: `def _render(stages, image, regions, mirror, editor=None, pack=None, locate=None, source_language=None)` - Output page. Mirrored: the page is flipped, sound effects left in the art are put back
- **function `_failed`** [L833-835]: `def _failed(page, exc)`
- **function `recognise_page`** [L838-881]: `def recognise_page(ctx, stages, number, name, image, raw, source_language, target_code, notebook)` - Detection and recognition of one page (always on the original page). The characters it shows
- **function `_dialogue`** [L884-887]: `def _dialogue(page)` - The page's lines as the next page's translator sees them (after the review).
- **function `translate_page`** [L890-928]: `def translate_page(ctx, stages, page, image, source_language, target_code, notebook, summaries, dialogue=None)` - Translation of a recognised page; its summary feeds the next page's translation. Returns
- **function `_base_deps`** [L931-933]: `def _base_deps(page, stages, source_language, target_code)`
- **function `_merge`** [L936-940]: `def _merge(notebook, update, page)`
- **function `_translate`** [L943-959]: `def _translate(ctx, image, page, regions, notebook, summaries, source_language, target_code, dialogue, base_deps)`
- **function `review_group`** [L962-974]: `def review_group(ctx, stages, group, images, notebook, source_language, target_code)` - The literary review mechanism over ``group`` (translated pages), unit by unit.
- **function `_unit_deps`** [L977-981]: `def _unit_deps(unit, stages, source_language, target_code, stage)`
- **function `_review_unit`** [L984-1025]: `def _review_unit(ctx, stages, unit, images, notebook, source_language, target_code)`
- **function `_apply_issues`** [L1028-1069]: `def _apply_issues(ctx, stages, unit, images, by_label, issues, notebook, source_language, target_code)` - Apply review findings in place, or by one correction call for those whose span is not found;
- **function `_reread`** [L1072-1097]: `def _reread(ctx, stages, unit, images, by_label, rereads, notebook, source_language, target_code)` - Fresh reading of doubted lettering, then a retranslation of the regions whose reading
- **function `_locator`** [L1100-1114]: `def _locator(ctx, page)` - Sign locator for the editor's fallback: a journaled vision call returning the lettering's
- **function `_quad`** [L1117-1121]: `def _quad(text)`
- **function `is_comic_page`** [L1128-1135]: `def is_comic_page(page)` - A page of panels to be read right to left: at least two panels or any balloon or sound
- **function `finish_page`** [L1138-1203]: `def finish_page(ctx, stages, page, image, source_language, target_code, mirror=False)` - Typesetting (at most one shorten call) and rendering; returns the output image (the
- **function `_write_cbz`** [L1208-1215]: `def _write_cbz(path, pages_dir, names, language=None, rtl=False)`
- **function `_write_pdf`** [L1218-1223]: `def _write_pdf(path, pages_dir, names, batch=8)` - A few pages at a time: a long comic's rendered pages do not fit in memory together.
- **function `_cell`** [L1226-1227]: `def _cell(text, rtl=False)`
- **function `render_review`** [L1230-1273]: `def render_review(comic, names, rtl, html_lang, mock)` - Side-by-side review page (relative links, escaped text).
- **function `_read_notebook`** [L1276-1282]: `def _read_notebook(path)`
- **function `_write_json`** [L1285-1286]: `def _write_json(path, data)`
- **function `_settle_budget`** [L1291-1302]: `def _settle_budget(store, comic_id, budget_usd)` - A task's budget is fixed by its first call. A higher ``--budget-usd`` on a later run is
- **function `_settled_cap`** [L1305-1312]: `def _settled_cap(store, comic_id, shared_cap)` - The task's shared output limit is fixed by its first call too: a rerun with another model
- **function `comic_id_for`** [L1315-1317]: `def comic_id_for(input_path, source_language, target_code)`
- **function `saved_page`** [L1320-1331]: `def saved_page(out, index, image_sha256=None)` - The record of a page an incremental run finished, or None: ``{"page", "notebook", "seen"}``.
- **function `run_comic`** [L1334-1515]: `def run_comic(input_path, out_dir, source_language, target_code, model='mock', model_config=None, budget_usd=1.0, pages=None, notebook_path=None, adapter_factory=None, stages=None, progress=None, sleep=None, mirror='auto', review=True, configuration=None, review_unit='page', recheck=True, edit_art_text=False, edit_budget_usd=1.0, edit_quality='medium', edit_client=None, placement_check=False, incremental=False, stop=None)` - Translate a comic into ``out_dir`` and return the validated comic dict.
- **function `_safe_print`** [L1520-1522]: `def _safe_print(text)`
- **function `summarize`** [L1525-1538]: `def summarize(comic, out_dir)`
- **function `_openai_image_client`** [L1541-1551]: `def _openai_image_client()` - OpenAI client for image edits; the key comes from OPENAI_API_KEY or the saved key store.
- **function `_catalogue_selection`** [L1554-1561]: `def _catalogue_selection(spec)`
- **function `catalogue_configuration`** [L1564-1586]: `def catalogue_configuration(translator, reviewer=None, recognizer=None)` - Model configuration from catalogue specs, built the way the web UI builds it (keys come
- **function `main`** [L1589-1638]: `def main(argv=None)`

