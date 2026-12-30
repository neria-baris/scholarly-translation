# `tests/comics/test_comic_chain.py`

- Source: [tests/comics/test_comic_chain.py](../../../../../tests/comics/test_comic_chain.py)
- Kind: python
- Lines: 69

## Module docstring

> COMIC integration: local detection feeds typesetting and rendering
> (audit/contracts/comic_translation.md, conductor acceptance).

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import detect` -> [scholarly_translation/comics/detect.py](../../scholarly_translation/comics/detect.py.md) (line 5, via unique basename)
- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 6, via unique basename)
- `from scholarly_translation.comics import typeset` -> [scholarly_translation/comics/typeset.py](../../scholarly_translation/comics/typeset.py.md) (line 7, via unique basename)

### External (third-party)

- `tests` (lines 8)

### Standard library

- `unittest` (lines 3)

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

- `HEBREW`

## Classes and functions

- **function `_typeset_page`** [L14-28]: `def _typeset_page(scale)`
- **class `ChainTests(unittest.TestCase)`** [L31-65]
- **test `ChainTests.test_detected_regions_take_the_translation_inside_the_balloon`** [L32-48]: `def test_detected_regions_take_the_translation_inside_the_balloon(self)`
- **test `ChainTests.test_render_replaces_the_source_lettering`** [L50-65]: `def test_render_replaces_the_source_lettering(self)`

