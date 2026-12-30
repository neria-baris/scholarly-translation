# `tests/comics/test_comic_detect.py`

- Source: [tests/comics/test_comic_detect.py](../../../../../tests/comics/test_comic_detect.py)
- Kind: python
- Lines: 144

## Module docstring

> COMIC-A (audit/contracts/comic_translation.md): local text/balloon detection on synthetic
> pages from ``comic_fixtures``. Offline, no model calls.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import detect` -> [scholarly_translation/comics/detect.py](../../scholarly_translation/comics/detect.py.md) (line 6, via unique basename)
- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 7, via unique basename)

### External (third-party)

- `PIL` (lines 83)
- `tests` (lines 8)

### Standard library

- `time` (lines 3)
- `unittest` (lines 4)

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

- `TOLERANCE`

## Classes and functions

- **function `_scaled`** [L13-14]: `def _scaled(box, scale)`
- **class `ComicDetectTests(unittest.TestCase)`** [L17-84]
- **method `ComicDetectTests.setUpClass`** [L19-25]: `def setUpClass(cls)` decorators: @classmethod
- **method `ComicDetectTests.match`** [L27-30]: `def match(self, page, found, truth)`
- **method `ComicDetectTests.check_page`** [L32-66]: `def check_page(self, page, found)`
- **test `ComicDetectTests.test_page_candidates`** [L68-69]: `def test_page_candidates(self)`
- **test `ComicDetectTests.test_double_scale_page`** [L71-73]: `def test_double_scale_page(self)`
- **test `ComicDetectTests.test_deterministic_and_input_untouched`** [L75-80]: `def test_deterministic_and_input_untouched(self)`
- **test `ComicDetectTests.test_blank_page_has_no_candidates`** [L82-84]: `def test_blank_page_has_no_candidates(self)`
- **class `SnapRegionTests(unittest.TestCase)`** [L87-140]
- **method `SnapRegionTests.setUpClass`** [L89-90]: `def setUpClass(cls)` decorators: @classmethod
- **test `SnapRegionTests.test_loose_boxes_are_tightened`** [L92-107]: `def test_loose_boxes_are_tightened(self)`
- **test `SnapRegionTests.test_art_text_has_no_interior`** [L109-119]: `def test_art_text_has_no_interior(self)`
- **test `SnapRegionTests.test_empty_art_and_clipping`** [L121-132]: `def test_empty_art_and_clipping(self)`
- **test `SnapRegionTests.test_deterministic_and_input_untouched`** [L134-140]: `def test_deterministic_and_input_untouched(self)`

