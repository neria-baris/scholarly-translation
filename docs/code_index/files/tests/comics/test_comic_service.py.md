# `tests/comics/test_comic_service.py`

- Source: [tests/comics/test_comic_service.py](../../../../../tests/comics/test_comic_service.py)
- Kind: python
- Lines: 232

## Module docstring

> COMICS-SCREEN (audit/contracts/comics_screen.md): the service behind the comics window and its
> routes. Offline: fake adapters, drawn pages.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import pipeline, service` -> [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md), [scholarly_translation/comics/service.py](../../scholarly_translation/comics/service.py.md) (line 21, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 22, via unique basename)

### External (third-party)

- `PIL` (lines 19)
- `tests` (lines 23)

### Standard library

- `__future__` (lines 3)
- `http` (lines 13)
- `io` (lines 5)
- `json` (lines 6)
- `pathlib` (lines 14)
- `re` (lines 7)
- `tempfile` (lines 8)
- `threading` (lines 9)
- `time` (lines 10)
- `unittest` (lines 11, 15)
- `urllib` (lines 16, 17)
- `zipfile` (lines 12)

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

- **function `cbz`** [L26-32]: `def cbz(pages=3, bad=())`
- **class `ServiceTests(unittest.TestCase)`** [L35-173]
- **method `ServiceTests.setUp`** [L36-44]: `def setUp(self)`
- **method `ServiceTests.add`** [L46-48]: `def add(self, content=None, name='ספר 1.cbz')`
- **method `ServiceTests.start`** [L50-57]: `def start(self, job_id, wait=True, jobs=None, **options)`
- **method `ServiceTests.wait`** [L59-65]: `def wait(self, jobs=None)`
- **method `ServiceTests.job`** [L67-68]: `def job(self, job_id, jobs=None)`
- **method `ServiceTests.refused`** [L70-73]: `def refused(self, code, action, *arguments, **options)`
- **test `ServiceTests.test_a_comic_from_upload_to_download`** [L75-93]: `def test_a_comic_from_upload_to_download(self)`
- **test `ServiceTests.test_a_bad_page_is_named_and_the_others_are_finished`** [L95-99]: `def test_a_bad_page_is_named_and_the_others_are_finished(self)`
- **test `ServiceTests.test_a_failed_page_is_downloaded_as_in_the_source`** [L101-108]: `def test_a_failed_page_is_downloaded_as_in_the_source(self)`
- **test `ServiceTests.test_pause_after_the_current_page_and_go_on`** [L110-134]: `def test_pause_after_the_current_page_and_go_on(self)`
- **test `ServiceTests.test_the_budget_pauses_and_can_only_grow`** [L136-141]: `def test_the_budget_pauses_and_can_only_grow(self)`
- **test `ServiceTests.test_a_program_closed_in_the_middle_leaves_a_paused_comic`** [L143-151]: `def test_a_program_closed_in_the_middle_leaves_a_paused_comic(self)`
- **test `ServiceTests.test_refusals`** [L153-167]: `def test_refusals(self)`
- **test `ServiceTests.test_estimates_follow_the_reader`** [L169-173]: `def test_estimates_follow_the_reader(self)`
- **class `RouteTests(unittest.TestCase)`** [L176-228]
- **method `RouteTests.setUp`** [L177-188]: `def setUp(self)`
- **method `RouteTests.post`** [L190-196]: `def post(self, route, body, token='token')`
- **test `RouteTests.test_every_reason_has_words_on_the_screen`** [L198-206]: `def test_every_reason_has_words_on_the_screen(self)`
- **test `RouteTests.test_page_and_its_files`** [L208-215]: `def test_page_and_its_files(self)`
- **test `RouteTests.test_upload_state_start_without_a_key_and_delete`** [L217-228]: `def test_upload_state_start_without_a_key_and_delete(self)`

