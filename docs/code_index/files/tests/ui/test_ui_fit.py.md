# `tests/ui/test_ui_fit.py`

- Source: [tests/ui/test_ui_fit.py](../../../../../tests/ui/test_ui_fit.py)
- Kind: python
- Lines: 57

## Module docstring

> Static checks for the one-screen layout (UI-POLISH / UI-FIT). Text-level only.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `pathlib` (lines 4)
- `re` (lines 2)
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

- `UI_DIR`

## Classes and functions

- **function `_read`** [L9-10]: `def _read(name)`
- **class `UiFitTests(unittest.TestCase)`** [L13-53]
- **test `UiFitTests.test_header_has_help_link`** [L14-18]: `def test_header_has_help_link(self)`
- **test `UiFitTests.test_footer_help_link_kept`** [L20-23]: `def test_footer_help_link_kept(self)`
- **test `UiFitTests.test_workspace_does_not_force_tall_page`** [L25-28]: `def test_workspace_does_not_force_tall_page(self)`
- **test `UiFitTests.test_processing_panel_padding_is_compact`** [L30-36]: `def test_processing_panel_padding_is_compact(self)`
- **test `UiFitTests.test_book_is_scaled_down`** [L38-39]: `def test_book_is_scaled_down(self)`
- **test `UiFitTests.test_compact_block_follows_laptop_marker_not_end_of_file`** [L41-46]: `def test_compact_block_follows_laptop_marker_not_end_of_file(self)`
- **test `UiFitTests.test_elements_kept`** [L48-53]: `def test_elements_kept(self)`

