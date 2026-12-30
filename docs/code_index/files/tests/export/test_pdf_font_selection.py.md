# `tests/export/test_pdf_font_selection.py`

- Source: [tests/export/test_pdf_font_selection.py](../../../../../tests/export/test_pdf_font_selection.py)
- Kind: python
- Lines: 106

## Module docstring

> Public export contract: selecting/rerendering fonts never translates text.

## Imports

### Internal (repo files)

- `from scholarly_translation.export import common` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 14, via unique basename)
- `from scholarly_translation.export.common import ExportError, list_pdf_fonts, resolve_hebrew_font` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 15, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 16, via unique basename)

### External (third-party)

- `pdfminer` (lines 12)
- `pdfplumber` (lines 11)

### Standard library

- `copy` (lines 2)
- `hashlib` (lines 3)
- `io` (lines 4)
- `json` (lines 5)
- `pathlib` (lines 8)
- `tempfile` (lines 6)
- `unittest` (lines 7, 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_pdf import _build_structure_from_lines` (line 17): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_pdf.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `PdfFontSelectionTests(unittest.TestCase)`** [L20-103]
- **method `PdfFontSelectionTests.setUp`** [L21-28]: `def setUp(self)`
- **test `PdfFontSelectionTests.test_all_five_faces_available_with_honest_license_metadata`** [L30-37]: `def test_all_five_faces_available_with_honest_license_metadata(self)`
- **test `PdfFontSelectionTests.test_each_font_embeds_its_regular_bold_faces_across_pages`** [L39-65]: `def test_each_font_embeds_its_regular_bold_faces_across_pages(self)`
- **test `PdfFontSelectionTests.test_unknown_or_path_selection_fails_closed`** [L67-70]: `def test_unknown_or_path_selection_fails_closed(self)`
- **test `PdfFontSelectionTests.test_missing_explicit_assets_never_substitute_host_fonts`** [L72-76]: `def test_missing_explicit_assets_never_substitute_host_fonts(self)`
- **test `PdfFontSelectionTests.test_reexport_preserves_text_and_manifest_without_model_requests`** [L78-83]: `def test_reexport_preserves_text_and_manifest_without_model_requests(self)`
- **test `PdfFontSelectionTests.test_long_body_starts_below_title_instead_of_leaving_empty_title_page`** [L85-91]: `def test_long_body_starts_below_title_instead_of_leaving_empty_title_page(self)`
- **test `PdfFontSelectionTests.test_david_license_distinction_is_recorded_only_for_david`** [L93-97]: `def test_david_license_distinction_is_recorded_only_for_david(self)`
- **test `PdfFontSelectionTests.test_bundled_source_and_built_hashes_match`** [L99-103]: `def test_bundled_source_and_built_hashes_match(self)`

