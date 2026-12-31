# `tests/ocr_fixture.py`

- Source: [tests/ocr_fixture.py](../../../../tests/ocr_fixture.py)
- Kind: python
- Lines: 139

## Module docstring

> Tiny original image-only PDF and fake-engine fixtures for Gate 3 OCR tests.

## Imports

### Internal (repo files)

- `from scholarly_translation.sources import scanned_ocr` -> [scholarly_translation/sources/scanned_ocr.py](../scholarly_translation/sources/scanned_ocr.py.md) (line 20, via unique basename)

### External (third-party)

- `PIL` (lines 15)
- `reportlab` (lines 16, 17, 18)

### Standard library

- `__future__` (lines 8)
- `io` (lines 10)
- `pathlib` (lines 12)
- `sys` (lines 11)
- `unittest` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/core/test_structure.py](core/test_structure.py.md) (line 14, import)
- [tests/sources/test_ocr.py](sources/test_ocr.py.md) (line 15, import)

## Top-level constants

- `BLURRED_FR_TEXT`
- `CLEAR_EN_TEXT`
- `SENTINEL_WORD`

## Classes and functions

- **function `_render_text_image`** [L27-37]: `def _render_text_image(text: str, size=(900, 220), blur: bool = False, font_path='arial.ttf') -> Image.Image`
- **function `_embed_image_page`** [L40-49]: `def _embed_image_page(c: canvas.Canvas, image: Image.Image, page_width: float, page_height: float) -> None`
- **function `build_image_only_fixture`** [L52-57]: `def build_image_only_fixture(path) -> None` - Single clear image-only English page, no text layer.
- **function `build_multi_page_mixed_fixture`** [L60-66]: `def build_multi_page_mixed_fixture(path) -> None` - Page 1 clear image-only English, page 2 blurred image-only French.
- **function `build_language_fixture`** [L69-78]: `def build_language_fixture(path, language='en') -> None` - Original clear/degraded synthetic pages; no claim about real scholarly accuracy.
- **function `build_digital_plus_image_fixture`** [L81-89]: `def build_digital_plus_image_fixture(path) -> None` - Page 1 real digital text, page 2 image-only: selection/skip producer-consumer fixture.
- **function `write_fake_tesseract`** [L92-133]: `def write_fake_tesseract(tmp_dir: Path, behavior: str) -> Path` - Write a tiny local fake engine implementing (image, 'stdout', '-l', lang, 'tsv') -> stdout/exit.
- **function `run_ocr_with`** [L136-139]: `def run_ocr_with(engine, pdf_path, document, folder) -> dict` - The app's local OCR of the scanned pages, with ``engine`` as the Tesseract executable.

