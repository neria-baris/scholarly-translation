# `tests/update/test_launcher_run.py`

- Source: [tests/update/test_launcher_run.py](../../../../../tests/update/test_launcher_run.py)
- Kind: python
- Lines: 138

## Module docstring

> Runs the real run-ui.ps1 on a throwaway install root with a stand-in app and pip (no network).

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 15, via unique basename)

### External (third-party)

- `tests` (lines 16)

### Standard library

- `base64` (lines 3)
- `hashlib` (lines 4)
- `json` (lines 5)
- `os` (lines 6)
- `pathlib` (lines 13)
- `shutil` (lines 7)
- `subprocess` (lines 8)
- `sysconfig` (lines 9)
- `tempfile` (lines 10)
- `unittest` (lines 11)
- `venv` (lines 12)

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

- `APP`
- `PIP`
- `ROOT`

## Classes and functions

- **class `LauncherRunTests(unittest.TestCase)`** [L39-134] decorators: @unittest.skipUnless(os.name == 'nt', 'the launcher is a Windows script')
- **method `LauncherRunTests.setUpClass`** [L41-52]: `def setUpClass(cls)` decorators: @classmethod
- **method `LauncherRunTests.setUp`** [L54-61]: `def setUp(self)`
- **method `LauncherRunTests.pointer`** [L63-64]: `def pointer(self, name, version)`
- **method `LauncherRunTests.read`** [L66-68]: `def read(self, name)`
- **method `LauncherRunTests.version`** [L70-84]: `def version(self, version, mode, requirements)`
- **method `LauncherRunTests.stage`** [L86-97]: `def stage(self, version, mode, requirements=b'old==1\n')`
- **method `LauncherRunTests.launch`** [L99-104]: `def launch(self)`
- **test `LauncherRunTests.test_a_working_update_ends_its_trial_at_the_first_heartbeat`** [L106-111]: `def test_a_working_update_ends_its_trial_at_the_first_heartbeat(self)`
- **test `LauncherRunTests.test_a_failing_update_is_rolled_back_with_its_packages`** [L113-118]: `def test_a_failing_update_is_rolled_back_with_its_packages(self)`
- **test `LauncherRunTests.test_an_unfinished_trial_goes_on_at_the_next_start`** [L120-126]: `def test_an_unfinished_trial_goes_on_at_the_next_start(self)`
- **test `LauncherRunTests.test_a_second_window_during_a_trial_does_not_roll_it_back`** [L128-134]: `def test_a_second_window_during_a_trial_does_not_roll_it_back(self)`

