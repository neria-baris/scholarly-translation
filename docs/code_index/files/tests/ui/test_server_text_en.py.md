# `tests/ui/test_server_text_en.py`

- Source: [tests/ui/test_server_text_en.py](../../../../../tests/ui/test_server_text_en.py)
- Kind: python
- Lines: 221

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

- **function `_numbered`** [L47-55]: `def _numbered(parts)`
- **function `_from_pct`** [L58-64]: `def _from_pct(s)`
- **function `_from_format`** [L67-73]: `def _from_format(s)`
- **function `_templates`** [L76-106]: `def _templates(path)`
- **function `source_templates`** [L109-124]: `def source_templates()` - Return {template: module} for every Hebrew UI template the server can produce.
- **function `server_table`** [L127-141]: `def server_table()` - SERVER_EN as {he: en}, read from the one-entry-per-line block in ui.js.
- **function `placeholders`** [L144-145]: `def placeholders(text)`
- **class `CoverageTests(unittest.TestCase)`** [L148-162] - Fail until the full table is inserted.
- **method `CoverageTests.setUpClass`** [L152-154]: `def setUpClass(cls)` decorators: @classmethod
- **test `CoverageTests.test_every_server_template_has_english`** [L156-158]: `def test_every_server_template_has_english(self)`
- **test `CoverageTests.test_no_dead_entries`** [L160-162]: `def test_no_dead_entries(self)`
- **class `TableShapeTests(unittest.TestCase)`** [L165-172]
- **test `TableShapeTests.test_entries_are_well_formed`** [L166-172]: `def test_entries_are_well_formed(self)`
- **class `ServerTextBehaviourTests(unittest.TestCase)`** [L176-217] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `ServerTextBehaviourTests.setUpClass`** [L178-183]: `def setUpClass(cls)` decorators: @classmethod
- **test `ServerTextBehaviourTests.test_behaviour`** [L185-217]: `def test_behaviour(self)`

