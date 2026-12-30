# `tests/ui/test_library_ui.py`

- Source: [tests/ui/test_library_ui.py](../../../../../tests/ui/test_library_ui.py)
- Kind: python
- Lines: 138

## Module docstring

> Static checks for the translation library UI (LIBRARY-HTML-INSTALLER B2).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `html` (lines 11)
- `pathlib` (lines 12)
- `re` (lines 7)
- `shutil` (lines 8)
- `subprocess` (lines 9)
- `unittest` (lines 10)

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

- `UI_DIR`

## Classes and functions

- **function `_read`** [L17-18]: `def _read(name)`
- **class `_Collector(HTMLParser)`** [L21-27]
- **method `_Collector.__init__`** [L22-24]: `def __init__(self)`
- **method `_Collector.handle_starttag`** [L26-27]: `def handle_starttag(self, tag, attrs)`
- **function `_elements`** [L30-33]: `def _elements(html)`
- **class `LibraryUiStaticTests(unittest.TestCase)`** [L36-127]
- **method `LibraryUiStaticTests.setUpClass`** [L38-43]: `def setUpClass(cls)` decorators: @classmethod
- **test `LibraryUiStaticTests.test_library_panel_present_hidden_and_labelled`** [L45-51]: `def test_library_panel_present_hidden_and_labelled(self)`
- **test `LibraryUiStaticTests.test_entry_points_in_header_and_start_panel`** [L53-62]: `def test_entry_points_in_header_and_start_panel(self)`
- **test `LibraryUiStaticTests.test_library_panel_in_show_list`** [L64-68]: `def test_library_panel_in_show_list(self)`
- **test `LibraryUiStaticTests.test_routes_and_formats`** [L70-78]: `def test_routes_and_formats(self)`
- **test `LibraryUiStaticTests.test_pdf_font_select_uses_available_fonts_and_job_default`** [L80-85]: `def test_pdf_font_select_uses_available_fonts_and_job_default(self)`
- **test `LibraryUiStaticTests.test_entries_are_accessible_and_escaped`** [L87-95]: `def test_entries_are_accessible_and_escaped(self)`
- **test `LibraryUiStaticTests.test_open_reuses_existing_poll`** [L97-100]: `def test_open_reuses_existing_poll(self)`
- **test `LibraryUiStaticTests.test_every_library_id_used_by_js_exists_in_html`** [L102-105]: `def test_every_library_id_used_by_js_exists_in_html(self)`
- **test `LibraryUiStaticTests.test_css_matches_theme_and_mobile`** [L107-115]: `def test_css_matches_theme_and_mobile(self)`
- **test `LibraryUiStaticTests.test_no_new_external_resources`** [L117-120]: `def test_no_new_external_resources(self)`
- **test `LibraryUiStaticTests.test_existing_flows_still_wired`** [L122-127]: `def test_existing_flows_still_wired(self)`
- **class `LibraryUiSyntaxTests(unittest.TestCase)`** [L131-134] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **test `LibraryUiSyntaxTests.test_ui_js_parses`** [L132-134]: `def test_ui_js_parses(self)`

