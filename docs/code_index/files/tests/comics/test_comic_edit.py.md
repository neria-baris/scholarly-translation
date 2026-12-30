# `tests/comics/test_comic_edit.py`

- Source: [tests/comics/test_comic_edit.py](../../../../../tests/comics/test_comic_edit.py)
- Kind: python
- Lines: 238

## Module docstring

> COMIC sign editing (audit/contracts/comic_sign_edit.md): offline, fake image client.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import edit` -> [scholarly_translation/comics/edit.py](../../scholarly_translation/comics/edit.py.md) (line 12, via unique basename)
- `from scholarly_translation.comics import pipeline` -> [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md) (line 176, via unique basename) (inside a function)

### External (third-party)

- `PIL` (lines 10, 81, 155, 212)

### Standard library

- `base64` (lines 2)
- `io` (lines 3)
- `json` (lines 4)
- `pathlib` (lines 7)
- `tempfile` (lines 5)
- `types` (lines 8)
- `unittest` (lines 6)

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

- **class `FakeImages`** [L15-42] - ``redraw_scene``: the re-lettering request ignores the mask and repaints everything; the
- **method `FakeImages.__init__`** [L19-20]: `def __init__(self, fail=False, redraw_scene=False)`
- **method `FakeImages.edit`** [L22-42]: `def edit(self, **kwargs)`
- **class `SignEditTests(unittest.TestCase)`** [L45-132]
- **method `SignEditTests.setUp`** [L46-49]: `def setUp(self)`
- **method `SignEditTests.page`** [L51-52]: `def page(self)`
- **test `SignEditTests.test_request_mask_and_prompt`** [L54-61]: `def test_request_mask_and_prompt(self)`
- **test `SignEditTests.test_only_the_sign_changes_and_cache_prevents_a_second_call`** [L63-75]: `def test_only_the_sign_changes_and_cache_prevents_a_second_call(self)`
- **test `SignEditTests.test_scene_redraw_is_rejected_then_cleaned_and_lettered_locally`** [L77-93]: `def test_scene_redraw_is_rejected_then_cleaned_and_lettered_locally(self)`
- **test `SignEditTests.test_unmetered_and_failed_edits_count_against_the_ceiling`** [L95-122]: `def test_unmetered_and_failed_edits_count_against_the_ceiling(self)`
- **test `SignEditTests.test_budget_and_failure`** [L124-132]: `def test_budget_and_failure(self)`
- **class `LocatedSignTests(unittest.TestCase)`** [L139-171]
- **test `LocatedSignTests.test_parse_quad`** [L140-146]: `def test_parse_quad(self)`
- **test `LocatedSignTests.test_geometry_from_quad_angle_and_upright`** [L148-152]: `def test_geometry_from_quad_angle_and_upright(self)`
- **test `LocatedSignTests.test_located_sign_is_cleaned_locally_and_lettered`** [L154-171]: `def test_located_sign_is_cleaned_locally_and_lettered(self)`
- **class `ArtTextSelectionTests(unittest.TestCase)`** [L174-195]
- **test `ArtTextSelectionTests.test_everything_lettered_in_the_art_goes_to_the_editor`** [L175-195]: `def test_everything_lettered_in_the_art_goes_to_the_editor(self)`
- **class `SignRouteTests(unittest.TestCase)`** [L198-206]
- **test `SignRouteTests.test_a_sign_skips_local_regeneration`** [L199-206]: `def test_a_sign_skips_local_regeneration(self)`
- **class `PreciseSignTests(unittest.TestCase)`** [L210-238]
- **test `PreciseSignTests.test_located_lettering_is_repainted_inside_its_polygon_only`** [L211-238]: `def test_located_lettering_is_repainted_inside_its_polygon_only(self)`

