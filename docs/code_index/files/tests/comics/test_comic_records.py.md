# `tests/comics/test_comic_records.py`

- Source: [tests/comics/test_comic_records.py](../../../../../tests/comics/test_comic_records.py)
- Kind: python
- Lines: 79

## Module docstring

> COMIC-0 data spine and fixture (audit/contracts/comic_translation.md).

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 5, via unique basename)

### External (third-party)

- `tests` (lines 6)

### Standard library

- `json` (lines 2)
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

- none

## Classes and functions

- **function `candidate`** [L9-13]: `def candidate(**overrides)`
- **class `RecordTests(unittest.TestCase)`** [L16-56]
- **test `RecordTests.test_ids`** [L17-19]: `def test_ids(self)`
- **test `RecordTests.test_candidate_validation`** [L21-30]: `def test_candidate_validation(self)`
- **test `RecordTests.test_region_page_comic_roundtrip`** [L32-42]: `def test_region_page_comic_roundtrip(self)`
- **test `RecordTests.test_region_errors`** [L44-56]: `def test_region_errors(self)`
- **class `FixtureTests(unittest.TestCase)`** [L59-75]
- **test `FixtureTests.test_fixture_page_is_deterministic_and_scaled`** [L60-66]: `def test_fixture_page_is_deterministic_and_scaled(self)`
- **test `FixtureTests.test_text_sits_inside_its_container`** [L68-75]: `def test_text_sits_inside_its_container(self)`

