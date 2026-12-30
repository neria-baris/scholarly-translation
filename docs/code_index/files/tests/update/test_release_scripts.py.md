# `tests/update/test_release_scripts.py`

- Source: [tests/update/test_release_scripts.py](../../../../../tests/update/test_release_scripts.py)
- Kind: python
- Lines: 308

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 14, via unique basename)

### External (third-party)

- `tests` (lines 15)

### Standard library

- `base64` (lines 1)
- `importlib` (lines 2)
- `json` (lines 3)
- `os` (lines 4)
- `pathlib` (lines 10)
- `subprocess` (lines 5)
- `sys` (lines 6)
- `tempfile` (lines 7)
- `types` (lines 11)
- `unittest` (lines 8, 12)
- `zipfile` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- `spec_from_file_location` line 21: `dynamic: REPO_ROOT / 'scripts' / 'release' / f'{name}.py'`

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `GIT_ENV`
- `REPO_ROOT`

## Classes and functions

- **function `_load`** [L20-24]: `def _load(name)`
- **function `git`** [L34-35]: `def git(repo, *args)`
- **class `AllowListTests(unittest.TestCase)`** [L38-54]
- **test `AllowListTests.test_excludes_everything_not_runtime`** [L39-45]: `def test_excludes_everything_not_runtime(self)`
- **test `AllowListTests.test_includes_runtime`** [L47-50]: `def test_includes_runtime(self)`
- **test `AllowListTests.test_every_allowed_path_passes_manifest_path_rules`** [L52-54]: `def test_every_allowed_path_passes_manifest_path_rules(self)`
- **class `ExportTests(unittest.TestCase)`** [L57-203]
- **method `ExportTests.setUp`** [L58-89]: `def setUp(self)`
- **method `ExportTests.args`** [L91-95]: `def args(self, **kw)`
- **method `ExportTests.run_release`** [L97-100]: `def run_release(self, **kw)`
- **test `ExportTests.test_dry_run_writes_nothing_and_prints_commands`** [L102-111]: `def test_dry_run_writes_nothing_and_prints_commands(self)`
- **test `ExportTests.test_execute_exports_allow_list_manifest_and_zip`** [L113-130]: `def test_execute_exports_allow_list_manifest_and_zip(self)`
- **test `ExportTests.test_dirty_runtime_path_fails`** [L132-135]: `def test_dirty_runtime_path_fails(self)`
- **test `ExportTests.test_untracked_runtime_file_fails_but_private_dirt_is_ignored`** [L137-142]: `def test_untracked_runtime_file_fails_but_private_dirt_is_ignored(self)`
- **test `ExportTests.test_dist_checkout_inside_repo_refused`** [L144-148]: `def test_dist_checkout_inside_repo_refused(self)`
- **method `ExportTests.commit_template`** [L150-156]: `def commit_template(self, files)`
- **test `ExportTests.test_template_files_copied_with_repo_filled_but_not_in_manifest`** [L158-169]: `def test_template_files_copied_with_repo_filled_but_not_in_manifest(self)`
- **test `ExportTests.test_template_may_not_replace_app_files`** [L171-174]: `def test_template_may_not_replace_app_files(self)`
- **test `ExportTests.test_owner_commands_upload_exe_only_when_built`** [L176-183]: `def test_owner_commands_upload_exe_only_when_built(self)`
- **test `ExportTests.test_execute_builds_setup_exe_embedding_the_zip`** [L186-203]: `def test_execute_builds_setup_exe_embedding_the_zip(self)` decorators: @unittest.skipUnless(build_release.find_csc(), 'csc.exe (.NET Framework 4) not available')
- **class `ReleaseTreeIsSelfContainedTests(unittest.TestCase)`** [L206-243] - The installed app contains only the runtime allow-list. Anything the app
- **test `ReleaseTreeIsSelfContainedTests.test_allow_listed_files_alone_pass_the_installer_verification`** [L211-243]: `def test_allow_listed_files_alone_pass_the_installer_verification(self)`
- **class `SetupExeSourceTests(unittest.TestCase)`** [L246-264]
- **test `SetupExeSourceTests.test_launcher_runs_install_ps1_without_admin_rights`** [L247-254]: `def test_launcher_runs_install_ps1_without_admin_rights(self)`
- **test `SetupExeSourceTests.test_dist_template_stores_files_byte_for_byte`** [L256-260]: `def test_dist_template_stores_files_byte_for_byte(self)`
- **test `SetupExeSourceTests.test_file_version_is_four_numeric_parts`** [L262-264]: `def test_file_version_is_four_numeric_parts(self)`
- **class `SigningTests(unittest.TestCase)`** [L267-304]
- **method `SigningTests.setUp`** [L268-271]: `def setUp(self)`
- **test `SigningTests.test_generate_key_outside_repo_and_sign_roundtrip`** [L273-284]: `def test_generate_key_outside_repo_and_sign_roundtrip(self)`
- **test `SigningTests.test_generate_key_refuses_path_inside_repo`** [L286-292]: `def test_generate_key_refuses_path_inside_repo(self)`
- **test `SigningTests.test_generate_key_does_not_overwrite`** [L294-298]: `def test_generate_key_does_not_overwrite(self)`
- **test `SigningTests.test_signing_with_key_inside_repo_refused`** [L300-304]: `def test_signing_with_key_inside_repo_refused(self)`

