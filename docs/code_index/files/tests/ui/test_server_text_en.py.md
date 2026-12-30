# `tests/ui/test_server_text_en.py`

- Source: [tests/ui/test_server_text_en.py](../../../../../tests/ui/test_server_text_en.py)
- Kind: python
- Lines: 216

## Module docstring

> Client-side English for server-produced Hebrew text (SERVER_EN / serverText in ui.js).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `ast` (lines 5)
- `json` (lines 6)
- `pathlib` (lines 12)
- `re` (lines 7)
- `shutil` (lines 8)
- `subprocess` (lines 9)
- `tempfile` (lines 10)
- `unittest` (lines 11)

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

- `COMPOSITE`
- `EXCLUDED_MODULES`
- `FMT`
- `FRAGMENTS`
- `HEB`
- `JS`
- `LEGACY`
- `PCT`
- `PKG`
- `ROOT`
- `SHORT_OK_MODULES`
- `STAGE_EXTRA`

## Classes and functions

- **function `_numbered`** [L42-50]: `def _numbered(parts)`
- **function `_from_pct`** [L53-59]: `def _from_pct(s)`
- **function `_from_format`** [L62-68]: `def _from_format(s)`
- **function `_templates`** [L71-101]: `def _templates(path)`
- **function `source_templates`** [L104-119]: `def source_templates()` - Return {template: module} for every Hebrew UI template the server can produce.
- **function `server_table`** [L122-136]: `def server_table()` - SERVER_EN as {he: en}, read from the one-entry-per-line block in ui.js.
- **function `placeholders`** [L139-140]: `def placeholders(text)`
- **class `CoverageTests(unittest.TestCase)`** [L143-157] - Fail until the full table is inserted.
- **method `CoverageTests.setUpClass`** [L147-149]: `def setUpClass(cls)` decorators: @classmethod
- **test `CoverageTests.test_every_server_template_has_english`** [L151-153]: `def test_every_server_template_has_english(self)`
- **test `CoverageTests.test_no_dead_entries`** [L155-157]: `def test_no_dead_entries(self)`
- **class `TableShapeTests(unittest.TestCase)`** [L160-167]
- **test `TableShapeTests.test_entries_are_well_formed`** [L161-167]: `def test_entries_are_well_formed(self)`
- **class `ServerTextBehaviourTests(unittest.TestCase)`** [L171-212] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `ServerTextBehaviourTests.setUpClass`** [L173-178]: `def setUpClass(cls)` decorators: @classmethod
- **test `ServerTextBehaviourTests.test_behaviour`** [L180-212]: `def test_behaviour(self)`

