# `scholarly_translation/comics/service.py`

- Source: [scholarly_translation/comics/service.py](../../../../../scholarly_translation/comics/service.py)
- Kind: python
- Lines: 301

## Module docstring

> Comics of the application's comics screen (audit/contracts/comics_screen.md): upload, start,
> pause, go on, page view and download. One comic is translated at a time; the work itself is
> ``pipeline.run_comic(incremental=True)``. A comic's folder: ``job.json``, ``source.<ext>`` and
> ``work/`` (what the pipeline writes). Keys never reach it.

## Imports

### Internal (repo files)

- `from . import model, pipeline` -> [scholarly_translation/comics/model.py](model.py.md), [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 17, via relative)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 18, via relative)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 45, via relative) (inside a function)
- `from ..learning.controls import learning_model_options` -> [scholarly_translation/learning/controls.py](../learning/controls.py.md) (line 56, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 5)
- `contextlib` (lines 7)
- `json` (lines 8)
- `math` (lines 9)
- `pathlib` (lines 15)
- `re` (lines 10)
- `secrets` (lines 11)
- `shutil` (lines 12)
- `threading` (lines 13)
- `time` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 264, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 345, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 928, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 941, import)
- [tests/comics/test_comic_service.py](../../tests/comics/test_comic_service.py.md) (line 20, import)

## Top-level constants

- `MAX_COMIC_BYTES`
- `SOL`
- `SUFFIXES`
- `TARGET`
- `_ID`

## Classes and functions

- **class `ComicServiceError(Exception)`** [L30-35] - ``code`` names the reason; the screen has its words.
- **method `ComicServiceError.__init__`** [L33-35]: `def __init__(self, code)`
- **function `require`** [L38-40]: `def require(condition, code)`
- **function `page_estimates`** [L43-51]: `def page_estimates()` - ``{model: {"own": usd, "sol": usd}}``: the list price of a page, by who reads it.
- **function `build_configuration`** [L54-60]: `def build_configuration(model, reading)` - The model translates and reviews; it also reads the page, or Sol does.
- **class `ComicJobs`** [L63-294]
- **method `ComicJobs.__init__`** [L64-78]: `def __init__(self, root)`
- **method `ComicJobs._update`** [L81-85]: `def _update(self, job, **fields)`
- **method `ComicJobs._job`** [L87-90]: `def _job(self, job_id)`
- **method `ComicJobs._work`** [L92-93]: `def _work(self, job)`
- **method `ComicJobs._source`** [L95-96]: `def _source(self, job)`
- **method `ComicJobs._finished`** [L98-102]: `def _finished(self, job)` - Numbers of the pages an incremental run saved.
- **method `ComicJobs._selected`** [L104-105]: `def _selected(self, job)`
- **method `ComicJobs._spent`** [L107-116]: `def _spent(self, job)`
- **method `ComicJobs.view`** [L118-124]: `def view(self, job)`
- **method `ComicJobs.state`** [L126-129]: `def state(self)`
- **method `ComicJobs.add`** [L132-170]: `def add(self, name, stream, length)` - Save an uploaded comic; ``stream`` is read to ``length`` bytes.
- **method `ComicJobs.configuration`** [L172-175]: `def configuration(self, job_id, model=None, reading=None)` - The model configuration a start would use; what the first start chose stays.
- **method `ComicJobs.start`** [L177-205]: `def start(self, job_id, configuration, adapter_factory, *, source_language=None, model=None, reading=None, pages='', budget_usd=None)` - First start, going on after a pause, repeating failed pages, or adding pages. The language,
- **method `ComicJobs._run`** [L207-239]: `def _run(self, job, configuration, adapter_factory, pause)`
- **method `ComicJobs.pause`** [L241-246]: `def pause(self, job_id)`
- **method `ComicJobs.delete`** [L248-254]: `def delete(self, job_id)`
- **method `ComicJobs.page`** [L257-268]: `def page(self, job_id, number)` - The texts of a finished page and the marks a person should look at.
- **method `ComicJobs.image`** [L270-273]: `def image(self, job_id, number, original=False)`
- **method `ComicJobs.download`** [L275-294]: `def download(self, job_id, kind)` - ``(path, file name, media type)`` of the finished pages as one file; a page that failed
- **function `_reason`** [L297-301]: `def _reason(page)`

