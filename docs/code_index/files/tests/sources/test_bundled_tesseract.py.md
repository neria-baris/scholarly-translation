# `tests/sources/test_bundled_tesseract.py`

- Source: [tests/sources/test_bundled_tesseract.py](../../../../../tests/sources/test_bundled_tesseract.py)
- Kind: python
- Lines: 94

## Module docstring

> The bundled Tesseract engine: pinned files, licenses, lookup order and a real run.

## Imports

### Internal (repo files)

- `from scholarly_translation.sources import scanned_ocr` -> [scholarly_translation/sources/scanned_ocr.py](../../scholarly_translation/sources/scanned_ocr.py.md) (line 11, via unique basename)

### External (third-party)

- `PIL` (lines 76)

### Standard library

- `hashlib` (lines 2)
- `json` (lines 3)
- `os` (lines 4)
- `pathlib` (lines 8)
- `subprocess` (lines 5)
- `tempfile` (lines 6)
- `unittest` (lines 7, 9)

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

- `BUNDLE`
- `SPEC`

## Classes and functions

- **function `sha256`** [L17-18]: `def sha256(path)`
- **class `BundleContentsTests(unittest.TestCase)`** [L21-52]
- **test `BundleContentsTests.test_every_pinned_file_is_present_with_its_hash`** [L22-30]: `def test_every_pinned_file_is_present_with_its_hash(self)`
- **test `BundleContentsTests.test_no_unlisted_binaries`** [L32-35]: `def test_no_unlisted_binaries(self)`
- **test `BundleContentsTests.test_license_texts_for_every_component`** [L37-47]: `def test_license_texts_for_every_component(self)`
- **test `BundleContentsTests.test_bundled_language_models_cover_every_ocr_language`** [L49-52]: `def test_bundled_language_models_cover_every_ocr_language(self)`
- **class `LookupOrderTests(unittest.TestCase)`** [L55-70]
- **test `LookupOrderTests.test_explicit_override_wins`** [L56-61]: `def test_explicit_override_wins(self)`
- **test `LookupOrderTests.test_bundled_engine_used_without_any_system_install`** [L64-70]: `def test_bundled_engine_used_without_any_system_install(self)` decorators: @unittest.skipUnless(os.name == 'nt', 'the bundled engine is a Windows build')
- **class `BundledEngineRunsTests(unittest.TestCase)`** [L74-90] decorators: @unittest.skipUnless(os.name == 'nt', 'the bundled engine is a Windows build')
- **test `BundledEngineRunsTests.test_reads_an_english_page`** [L75-90]: `def test_reads_an_english_page(self)`

