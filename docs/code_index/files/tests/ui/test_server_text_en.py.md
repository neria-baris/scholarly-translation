# `tests/ui/test_server_text_en.py`

- Source: [tests/ui/test_server_text_en.py](../../../../../tests/ui/test_server_text_en.py)
- Kind: python
- Lines: 223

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

- **function `_numbered`** [L49-57]: `def _numbered(parts)`
- **function `_from_pct`** [L60-66]: `def _from_pct(s)`
- **function `_from_format`** [L69-75]: `def _from_format(s)`
- **function `_templates`** [L78-108]: `def _templates(path)`
- **function `source_templates`** [L111-126]: `def source_templates()` - Return {template: module} for every Hebrew UI template the server can produce.
- **function `server_table`** [L129-143]: `def server_table()` - SERVER_EN as {he: en}, read from the one-entry-per-line block in ui.js.
- **function `placeholders`** [L146-147]: `def placeholders(text)`
- **class `CoverageTests(unittest.TestCase)`** [L150-164] - Fail until the full table is inserted.
- **method `CoverageTests.setUpClass`** [L154-156]: `def setUpClass(cls)` decorators: @classmethod
- **test `CoverageTests.test_every_server_template_has_english`** [L158-160]: `def test_every_server_template_has_english(self)`
- **test `CoverageTests.test_no_dead_entries`** [L162-164]: `def test_no_dead_entries(self)`
- **class `TableShapeTests(unittest.TestCase)`** [L167-174]
- **test `TableShapeTests.test_entries_are_well_formed`** [L168-174]: `def test_entries_are_well_formed(self)`
- **class `ServerTextBehaviourTests(unittest.TestCase)`** [L178-219] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `ServerTextBehaviourTests.setUpClass`** [L180-185]: `def setUpClass(cls)` decorators: @classmethod
- **test `ServerTextBehaviourTests.test_behaviour`** [L187-219]: `def test_behaviour(self)`

