# `scholarly_translation/comics/service.py`

- Source: [scholarly_translation/comics/service.py](../../../../../scholarly_translation/comics/service.py)
- Kind: python
- Lines: 328

## Module docstring

> Comics of the application's comics screen (audit/contracts/comics_screen.md): upload, start,
> pause, go on, page view and download. One comic is translated at a time and the others wait in line
> (status "waiting"; in memory only, like the keys); the work itself is
> ``pipeline.run_comic(incremental=True)``. A comic's folder: ``job.json``, ``source.<ext>`` and
> ``work/`` (what the pipeline writes). Keys never reach it.

## Imports

### Internal (repo files)

- `from . import model, pipeline` -> [scholarly_translation/comics/model.py](model.py.md), [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 18, via relative)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 19, via relative)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 46, via relative) (inside a function)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 57, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `contextlib` (lines 8)
- `json` (lines 9)
- `math` (lines 10)
- `pathlib` (lines 16)
- `re` (lines 11)
- `secrets` (lines 12)
- `shutil` (lines 13)
- `threading` (lines 14)
- `time` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 268, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 349, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 934, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 947, import)
- [tests/comics/test_comic_service.py](../../tests/comics/test_comic_service.py.md) (line 21, import)

## Top-level constants

- `MAX_COMIC_BYTES`
- `SOL`
- `SUFFIXES`
- `TARGET`
- `_ID`

## Classes and functions

- **class `ComicServiceError(Exception)`** [L31-36] - ``code`` names the reason; the screen has its words.
- **method `ComicServiceError.__init__`** [L34-36]: `def __init__(self, code)`
- **function `require`** [L39-41]: `def require(condition, code)`
- **function `page_estimates`** [L44-52]: `def page_estimates()` - ``{model: {"own": usd, "sol": usd}}``: the list price of a page, by who reads it.
- **function `build_configuration`** [L55-61]: `def build_configuration(model, reading)` - The model translates and reviews; it also reads the page, or Sol does.
- **class `ComicJobs`** [L64-321]
- **method `ComicJobs.__init__`** [L65-80]: `def __init__(self, root)`
- **method `ComicJobs._update`** [L83-87]: `def _update(self, job, **fields)`
- **method `ComicJobs._job`** [L89-92]: `def _job(self, job_id)`
- **method `ComicJobs._work`** [L94-95]: `def _work(self, job)`
- **method `ComicJobs._source`** [L97-98]: `def _source(self, job)`
- **method `ComicJobs._finished`** [L100-104]: `def _finished(self, job)` - Numbers of the pages an incremental run saved.
- **method `ComicJobs._selected`** [L106-107]: `def _selected(self, job)`
- **method `ComicJobs._spent`** [L109-118]: `def _spent(self, job)`
- **method `ComicJobs.view`** [L120-127]: `def view(self, job)`
- **method `ComicJobs.state`** [L129-132]: `def state(self)`
- **method `ComicJobs.add`** [L135-173]: `def add(self, name, stream, length)` - Save an uploaded comic; ``stream`` is read to ``length`` bytes.
- **method `ComicJobs.configuration`** [L175-178]: `def configuration(self, job_id, model=None, reading=None)` - The model configuration a start would use; what the first start chose stays.
- **method `ComicJobs.start`** [L180-210]: `def start(self, job_id, configuration, adapter_factory, *, source_language=None, model=None, reading=None, pages='', budget_usd=None, right_to_left=None)` - First start, going on after a pause, repeating failed pages, or adding pages. The language,
- **method `ComicJobs._start_next`** [L212-225]: `def _start_next(self)`
- **method `ComicJobs._run`** [L227-263]: `def _run(self, job, configuration, adapter_factory, pause)`
- **method `ComicJobs.pause`** [L265-273]: `def pause(self, job_id)`
- **method `ComicJobs.delete`** [L275-281]: `def delete(self, job_id)`
- **method `ComicJobs.page`** [L284-295]: `def page(self, job_id, number)` - The texts of a finished page and the marks a person should look at.
- **method `ComicJobs.image`** [L297-300]: `def image(self, job_id, number, original=False)`
- **method `ComicJobs.download`** [L302-321]: `def download(self, job_id, kind)` - ``(path, file name, media type)`` of the finished pages as one file; a page that failed
- **function `_reason`** [L324-328]: `def _reason(page)`

