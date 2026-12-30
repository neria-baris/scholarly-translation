# `scholarly_translation/comics/pipeline.py`

- Source: [scholarly_translation/comics/pipeline.py](../../../../../scholarly_translation/comics/pipeline.py)
- Kind: python
- Lines: 1431

## Module docstring

> COMIC pipeline and CLI (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- `from ..translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 31, via relative)
- `from . import model` -> [scholarly_translation/comics/model.py](model.py.md) (line 32, via relative)
- `from . import review` -> [scholarly_translation/comics/review.py](review.py.md) (line 33, via relative)
- `from . import edit` -> [scholarly_translation/comics/edit.py](edit.py.md) (line 34, via relative)
- `from ..app_paths import atomic_write_text` -> [scholarly_translation/app_paths.py](../app_paths.py.md) (line 35, via relative)
- `from ..budget.reasoning_budget import review_reasoning_headroom` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 36, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 37, via relative)
- `from . import records` -> [scholarly_translation/comics/records.py](records.py.md) (line 38, via relative)
- `from ..translate.job_blocks import AUTO_ACCEPT_BELOW_USD, AUTO_ACCEPT_MAX_STREAK, AUTO_RETRY_DELAYS` -> [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 39, via relative)
- `from ..models.adapter import OpenAIConfigurationError, TextGenerationResult, build_translation_adapter` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 40, via relative)
- `from ..models.config import ModelConfigError, ModelConfiguration, load_model_configuration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 41, via relative)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 42, via relative)
- `from ..translate.translation import TranslationBudgetError` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 43, via relative)
- `from ..core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 44, via relative)
- `from . import detect` -> [scholarly_translation/comics/detect.py](detect.py.md) (line 75, via relative) (inside a function)
- `from . import typeset` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 76, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 242, via relative) (inside a function)
- `from . import typeset` -> [scholarly_translation/comics/typeset.py](typeset.py.md) (line 641, via relative) (inside a function)
- `from ..export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 642, via relative) (inside a function)
- `from ..models.key_store import default_key_store` -> [scholarly_translation/models/key_store.py](../models/key_store.py.md) (line 1335, via relative) (inside a function)
- `from ..models.settings import ModelSettingsError, build_configuration` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 1357, via relative) (inside a function)

### External (third-party)

- `PIL` (lines 29, 640)
- `openai` (lines 1332)
- `pypdfium2` (lines 168)

### Standard library

- `__future__` (lines 13)
- `argparse` (lines 15)
- `contextlib` (lines 16)
- `hashlib` (lines 17)
- `html` (lines 18)
- `io` (lines 19)
- `json` (lines 20)
- `os` (lines 21)
- `pathlib` (lines 26)
- `re` (lines 22)
- `sys` (lines 23)
- `time` (lines 24)
- `types` (lines 27)
- `zipfile` (lines 25)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/comics/test_comic_edit.py](../../tests/comics/test_comic_edit.py.md) (line 176, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 20, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 98, import)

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
- `_FATAL`

## Classes and functions

- **class `ComicPipelineError(Exception)`** [L67-68] - User-facing reason why a comic cannot be processed.
- **function `default_stages`** [L73-82]: `def default_stages()` - The real detection and typesetting modules (imported when first needed).
- **function `natural_key`** [L87-88]: `def natural_key(name)`
- **function `parse_pages`** [L91-110]: `def parse_pages(spec, total=None)` - ``"1-5,8"`` -> sorted set of 1-based page numbers (None = all pages).
- **function `_decode_image`** [L113-124]: `def _decode_image(raw)`
- **function `_png_bytes`** [L127-130]: `def _png_bytes(image)`
- **function `_safe_member`** [L133-139]: `def _safe_member(name)`
- **function `open_input`** [L142-179]: `def open_input(path, stack)` - List of ``(name, load)`` pages of ``path`` in natural order; ``load()`` returns
- **function `_from_file`** [L182-183]: `def _from_file(path)`
- **function `_from_bytes`** [L186-187]: `def _from_bytes(raw)`
- **class `MockComicAdapter`** [L192-225] - No network: valid JSON derived from the request. Recognition answers one region per mark
- **method `MockComicAdapter.__init__`** [L196-197]: `def __init__(self)`
- **method `MockComicAdapter.generate`** [L199-225]: `def generate(self, prompt_text, model)`
- **function `_mock_adapter_factory`** [L228-230]: `def _mock_adapter_factory()`
- **function `_configured_adapter_factory`** [L233-258]: `def _configured_adapter_factory()` - Real provider adapters the way the web UI builds them: the key comes from the provider's
- **class `_Context`** [L263-411]
- **method `_Context.__init__`** [L264-277]: `def __init__(self, job_id, configuration, store, journal, budget_usd, adapter_factory, sleep, review=False, review_unit='page', recheck=True)`
- **method `_Context.spent`** [L279-284]: `def spent(self)`
- **method `_Context.release_stop`** [L286-300]: `def release_stop(self, base)` - The user's standing rule for a failed provider call: while this failure row has cost less
- **method `_Context.recover_lost`** [L302-317]: `def recover_lost(self)` - A run that was killed, or an adapter that raised, leaves a call without an outcome, which
- **method `_Context._steps`** [L319-323]: `def _steps(self, stage, cap, role)` - ``(row, dependencies)`` of the journaled steps of one stage, output limit and model.
- **method `_Context._larger_cap`** [L325-330]: `def _larger_cap(self, prompt, role, cap, wanted)` - ``cap`` raised towards ``wanted`` within the model's and the task's limits, when the
- **method `_Context._first_cap`** [L332-346]: `def _first_cap(self, stage, prompt, dependencies, wanted_cap, role)` - The first attempt's output limit, with room for the model's reasoning (it counts as output).
- **method `_Context._was_truncated`** [L348-350]: `def _was_truncated(self, stage, cap, role, deps)`
- **method `_Context.call`** [L352-411]: `def call(self, stage, prompt, validator, dependencies, wanted_cap, role=ROLE)` - One controlled call with the automatic retry rule: a failed, truncated or invalid answer
- **function `_cap`** [L414-415]: `def _cap(base, count, each)`
- **function `check_placement`** [L420-452]: `def check_placement(ctx, stages, page, image, base_deps)` - One vision call per page: does each region's frame enclose its own lettering? A region
- **function `drop_duplicate_boxes`** [L455-465]: `def drop_duplicate_boxes(page, limit=0.5)` - A region whose box almost coincides with an earlier region's (the recogniser placed two
- **function `_iou`** [L468-473]: `def _iou(a, b)`
- **function `apply_kinds`** [L476-481]: `def apply_kinds(regions)` - Lettering on an object (kind sign) is set on a backing patch, never as a balloon: the
- **function `resolve_shared_words`** [L484-532]: `def resolve_shared_words(regions)` - A word claimed by several regions (a region's lettering grew into a neighbour's) belongs
- **function `separate_regions`** [L535-572]: `def separate_regions(regions, gap=4, key='interior')` - Split the space between neighbouring regions by their actual lettering: a point of a
- **function `_gap_y`** [L575-576]: `def _gap_y(box, y)`
- **function `_dist`** [L579-587]: `def _dist(boxes, x, y)`
- **function `make_room`** [L590-596]: `def make_room(regions)` - ``room``: the whole balloon area, kept off the neighbours, for text that does not fit
- **function `should_mirror`** [L599-608]: `def should_mirror(mirror, source_language, target_code)` - ``auto``: mirror the page when a left-to-right comic is translated into a right-to-left
- **function `_fit_region`** [L611-626]: `def _fit_region(stages, region, font, rtl, size, mirror=False)` - Layout in output-page coordinates: on a mirrored page it is fitted to the mirrored region.
- **function `is_art_text`** [L629-633]: `def is_art_text(region)` - Lettering that belongs to the artwork rather than to a plain balloon or caption: sound
- **function `draw_footnotes`** [L636-689]: `def draw_footnotes(image, notes, pack=None)` - Translator's footnotes for scene lettering kept in the original: a numbered marker beside
- **function `_render`** [L692-743]: `def _render(stages, image, regions, mirror, editor=None, pack=None, locate=None, source_language=None)` - Output page. Mirrored: the page is flipped, sound effects left in the art are put back
- **function `_failed`** [L746-748]: `def _failed(page, exc)`
- **function `prepare_page`** [L751-820]: `def prepare_page(ctx, stages, number, name, image, raw, source_language, target_code, notebook, summaries, dialogue=None)` - Detection, recognition and translation of one page (always on the original page). The
- **function `_base_deps`** [L823-825]: `def _base_deps(page, stages, source_language, target_code)`
- **function `_merge`** [L828-832]: `def _merge(notebook, update, page)`
- **function `_translate`** [L835-848]: `def _translate(ctx, image, page, regions, notebook, summaries, source_language, target_code, dialogue, base_deps)`
- **function `review_group`** [L851-863]: `def review_group(ctx, stages, group, images, notebook, source_language, target_code)` - The literary review mechanism over ``group`` (translated pages), unit by unit.
- **function `_unit_deps`** [L866-870]: `def _unit_deps(unit, stages, source_language, target_code, stage)`
- **function `_review_unit`** [L873-914]: `def _review_unit(ctx, stages, unit, images, notebook, source_language, target_code)`
- **function `_apply_issues`** [L917-958]: `def _apply_issues(ctx, stages, unit, images, by_label, issues, notebook, source_language, target_code)` - Apply review findings in place, or by one correction call for those whose span is not found;
- **function `_reread`** [L961-986]: `def _reread(ctx, stages, unit, images, by_label, rereads, notebook, source_language, target_code)` - Fresh reading of doubted lettering, then a retranslation of the regions whose reading
- **function `_locator`** [L989-1003]: `def _locator(ctx, page)` - Sign locator for the editor's fallback: a journaled vision call returning the lettering's
- **function `_quad`** [L1006-1010]: `def _quad(text)`
- **function `is_comic_page`** [L1016-1023]: `def is_comic_page(page)` - A page of panels to be read right to left: at least two panels or any balloon or sound
- **function `finish_page`** [L1026-1085]: `def finish_page(ctx, stages, page, image, source_language, target_code, mirror=False)` - Typesetting (at most one shorten call) and rendering; returns the output image (the
- **function `_write_cbz`** [L1090-1097]: `def _write_cbz(path, pages_dir, names, language=None, rtl=False)`
- **function `_write_pdf`** [L1100-1105]: `def _write_pdf(path, pages_dir, names, batch=8)` - A few pages at a time: a long comic's rendered pages do not fit in memory together.
- **function `_cell`** [L1108-1109]: `def _cell(text, rtl=False)`
- **function `render_review`** [L1112-1155]: `def render_review(comic, names, rtl, html_lang, mock)` - Side-by-side review page (relative links, escaped text).
- **function `_read_notebook`** [L1158-1164]: `def _read_notebook(path)`
- **function `_write_json`** [L1167-1168]: `def _write_json(path, data)`
- **function `_settle_budget`** [L1173-1184]: `def _settle_budget(store, comic_id, budget_usd)` - A task's budget is fixed by its first call. A higher ``--budget-usd`` on a later run is
- **function `_settled_cap`** [L1187-1194]: `def _settled_cap(store, comic_id, shared_cap)` - The task's shared output limit is fixed by its first call too: a rerun with another model
- **function `run_comic`** [L1197-1304]: `def run_comic(input_path, out_dir, source_language, target_code, model='mock', model_config=None, budget_usd=1.0, pages=None, notebook_path=None, adapter_factory=None, stages=None, progress=None, sleep=None, mirror='auto', review=True, configuration=None, review_unit='page', recheck=True, edit_art_text=False, edit_budget_usd=1.0, edit_quality='medium', edit_client=None, placement_check=False)` - Translate a comic into ``out_dir`` and return the validated comic dict.
- **function `_safe_print`** [L1309-1311]: `def _safe_print(text)`
- **function `summarize`** [L1314-1327]: `def summarize(comic, out_dir)`
- **function `_openai_image_client`** [L1330-1340]: `def _openai_image_client()` - OpenAI client for image edits; the key comes from OPENAI_API_KEY or the saved key store.
- **function `_catalogue_selection`** [L1343-1350]: `def _catalogue_selection(spec)`
- **function `catalogue_configuration`** [L1353-1375]: `def catalogue_configuration(translator, reviewer=None, recognizer=None)` - Model configuration from catalogue specs, built the way the web UI builds it (keys come
- **function `main`** [L1378-1427]: `def main(argv=None)`

