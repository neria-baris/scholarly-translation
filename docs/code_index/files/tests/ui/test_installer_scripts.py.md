# `tests/ui/test_installer_scripts.py`

- Source: [tests/ui/test_installer_scripts.py](../../../../../tests/ui/test_installer_scripts.py)
- Kind: python
- Lines: 178

## Module docstring

> Static, offline checks of the Windows installer/launcher scripts.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `pathlib` (lines 9)
- `re` (lines 7)
- `unittest` (lines 8)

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

- `IMPORT_NAMES`
- `ROOT`

## Classes and functions

- **function `_read`** [L17-18]: `def _read(name: str) -> str`
- **function `_requirement_imports`** [L21-29]: `def _requirement_imports() -> set`
- **function `_verify_modules`** [L32-36]: `def _verify_modules(text: str) -> set`
- **function `_function_body`** [L39-51]: `def _function_body(text: str, name: str) -> str`
- **class `InstallScriptTests(unittest.TestCase)`** [L54-138]
- **method `InstallScriptTests.setUp`** [L55-56]: `def setUp(self)`
- **test `InstallScriptTests.test_ascii_only`** [L58-62]: `def test_ascii_only(self)`
- **test `InstallScriptTests.test_winget_per_user_install`** [L64-69]: `def test_winget_per_user_install(self)`
- **test `InstallScriptTests.test_python_org_fallback_https_quiet_per_user`** [L71-85]: `def test_python_org_fallback_https_quiet_per_user(self)`
- **test `InstallScriptTests.test_winget_tried_before_download`** [L87-91]: `def test_winget_tried_before_download(self)`
- **test `InstallScriptTests.test_path_refresh_from_registry`** [L93-97]: `def test_path_refresh_from_registry(self)`
- **test `InstallScriptTests.test_find_python_probes_explicit_versions_first`** [L99-109]: `def test_find_python_probes_explicit_versions_first(self)`
- **test `InstallScriptTests.test_per_user_install_dirs_probed`** [L111-114]: `def test_per_user_install_dirs_probed(self)`
- **test `InstallScriptTests.test_missing_python_triggers_install_and_retry`** [L116-120]: `def test_missing_python_triggers_install_and_retry(self)`
- **test `InstallScriptTests.test_ui_stays_responsive`** [L122-124]: `def test_ui_stays_responsive(self)`
- **test `InstallScriptTests.test_pip_upgraded_before_requirements`** [L126-129]: `def test_pip_upgraded_before_requirements(self)`
- **test `InstallScriptTests.test_unhealthy_venv_fallback_kept`** [L131-134]: `def test_unhealthy_venv_fallback_kept(self)`
- **test `InstallScriptTests.test_verify_list_matches_requirements`** [L136-138]: `def test_verify_list_matches_requirements(self)`
- **class `RunUiScriptTests(unittest.TestCase)`** [L141-158]
- **method `RunUiScriptTests.setUp`** [L142-143]: `def setUp(self)`
- **test `RunUiScriptTests.test_no_python39_candidate`** [L145-146]: `def test_no_python39_candidate(self)`
- **test `RunUiScriptTests.test_explicit_versions_before_bare_commands`** [L148-154]: `def test_explicit_versions_before_bare_commands(self)`
- **test `RunUiScriptTests.test_checks_version_and_requirements`** [L156-158]: `def test_checks_version_and_requirements(self)`
- **class `InstallBatAndDocTests(unittest.TestCase)`** [L161-174]
- **test `InstallBatAndDocTests.test_install_bat_checks_powershell_and_pauses`** [L162-166]: `def test_install_bat_checks_powershell_and_pauses(self)`
- **test `InstallBatAndDocTests.test_install_doc_describes_automatic_python`** [L168-174]: `def test_install_doc_describes_automatic_python(self)`

