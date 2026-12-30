# `tests/comics/test_comic_service.py`

- Source: [tests/comics/test_comic_service.py](../../../../../tests/comics/test_comic_service.py)
- Kind: python
- Lines: 224

## Module docstring

> COMICS-SCREEN (audit/contracts/comics_screen.md): the service behind the comics window and its
> routes. Offline: fake adapters, drawn pages.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import pipeline, service` -> [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md), [scholarly_translation/comics/service.py](../../scholarly_translation/comics/service.py.md) (line 20, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 21, via unique basename)

### External (third-party)

- `PIL` (lines 18)
- `tests` (lines 22)

### Standard library

- `__future__` (lines 3)
- `http` (lines 12)
- `io` (lines 5)
- `json` (lines 6)
- `pathlib` (lines 13)
- `re` (lines 7)
- `tempfile` (lines 8)
- `threading` (lines 9)
- `unittest` (lines 10, 14)
- `urllib` (lines 15, 16)
- `zipfile` (lines 11)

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

- **function `cbz`** [L25-31]: `def cbz(pages=3, bad=())`
- **class `ServiceTests(unittest.TestCase)`** [L34-165]
- **method `ServiceTests.setUp`** [L35-43]: `def setUp(self)`
- **method `ServiceTests.add`** [L45-47]: `def add(self, content=None, name='ספר 1.cbz')`
- **method `ServiceTests.start`** [L49-56]: `def start(self, job_id, wait=True, jobs=None, **options)`
- **method `ServiceTests.wait`** [L58-62]: `def wait(self, jobs=None)`
- **method `ServiceTests.job`** [L64-65]: `def job(self, job_id, jobs=None)`
- **method `ServiceTests.refused`** [L67-70]: `def refused(self, code, action, *arguments, **options)`
- **test `ServiceTests.test_a_comic_from_upload_to_download`** [L72-90]: `def test_a_comic_from_upload_to_download(self)`
- **test `ServiceTests.test_a_bad_page_is_named_and_the_others_are_finished`** [L92-96]: `def test_a_bad_page_is_named_and_the_others_are_finished(self)`
- **test `ServiceTests.test_a_failed_page_is_downloaded_as_in_the_source`** [L98-105]: `def test_a_failed_page_is_downloaded_as_in_the_source(self)`
- **test `ServiceTests.test_pause_after_the_current_page_and_go_on`** [L107-126]: `def test_pause_after_the_current_page_and_go_on(self)`
- **test `ServiceTests.test_the_budget_pauses_and_can_only_grow`** [L128-133]: `def test_the_budget_pauses_and_can_only_grow(self)`
- **test `ServiceTests.test_a_program_closed_in_the_middle_leaves_a_paused_comic`** [L135-143]: `def test_a_program_closed_in_the_middle_leaves_a_paused_comic(self)`
- **test `ServiceTests.test_refusals`** [L145-159]: `def test_refusals(self)`
- **test `ServiceTests.test_estimates_follow_the_reader`** [L161-165]: `def test_estimates_follow_the_reader(self)`
- **class `RouteTests(unittest.TestCase)`** [L168-220]
- **method `RouteTests.setUp`** [L169-180]: `def setUp(self)`
- **method `RouteTests.post`** [L182-188]: `def post(self, route, body, token='token')`
- **test `RouteTests.test_every_reason_has_words_on_the_screen`** [L190-198]: `def test_every_reason_has_words_on_the_screen(self)`
- **test `RouteTests.test_page_and_its_files`** [L200-207]: `def test_page_and_its_files(self)`
- **test `RouteTests.test_upload_state_start_without_a_key_and_delete`** [L209-220]: `def test_upload_state_start_without_a_key_and_delete(self)`

