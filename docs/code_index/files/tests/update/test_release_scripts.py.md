# `tests/update/test_release_scripts.py`

- Source: [tests/update/test_release_scripts.py](../../../../../tests/update/test_release_scripts.py)
- Kind: python
- Lines: 319

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 15, via unique basename)

### External (third-party)

- `tests` (lines 16)

### Standard library

- `base64` (lines 1)
- `importlib` (lines 2)
- `json` (lines 3)
- `os` (lines 4)
- `pathlib` (lines 11)
- `re` (lines 5)
- `subprocess` (lines 6)
- `sys` (lines 7)
- `tempfile` (lines 8)
- `types` (lines 12)
- `unittest` (lines 9, 13)
- `zipfile` (lines 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- `spec_from_file_location` line 22: `dynamic: REPO_ROOT / 'scripts' / 'release' / f'{name}.py'`

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `GIT_ENV`
- `REPO_ROOT`

## Classes and functions

- **function `_load`** [L21-25]: `def _load(name)`
- **function `git`** [L35-36]: `def git(repo, *args)`
- **class `AllowListTests(unittest.TestCase)`** [L39-55]
- **test `AllowListTests.test_excludes_everything_not_runtime`** [L40-46]: `def test_excludes_everything_not_runtime(self)`
- **test `AllowListTests.test_includes_runtime`** [L48-51]: `def test_includes_runtime(self)`
- **test `AllowListTests.test_every_allowed_path_passes_manifest_path_rules`** [L53-55]: `def test_every_allowed_path_passes_manifest_path_rules(self)`
- **class `ExportTests(unittest.TestCase)`** [L58-214]
- **method `ExportTests.setUp`** [L59-90]: `def setUp(self)`
- **method `ExportTests.args`** [L92-96]: `def args(self, **kw)`
- **method `ExportTests.run_release`** [L98-101]: `def run_release(self, **kw)`
- **test `ExportTests.test_dry_run_writes_nothing_and_prints_commands`** [L103-113]: `def test_dry_run_writes_nothing_and_prints_commands(self)`
- **test `ExportTests.test_execute_exports_allow_list_manifest_and_zip`** [L115-132]: `def test_execute_exports_allow_list_manifest_and_zip(self)`
- **test `ExportTests.test_a_version_without_notes_in_the_whats_new_window_is_refused`** [L134-141]: `def test_a_version_without_notes_in_the_whats_new_window_is_refused(self)`
- **test `ExportTests.test_dirty_runtime_path_fails`** [L143-146]: `def test_dirty_runtime_path_fails(self)`
- **test `ExportTests.test_untracked_runtime_file_fails_but_private_dirt_is_ignored`** [L148-153]: `def test_untracked_runtime_file_fails_but_private_dirt_is_ignored(self)`
- **test `ExportTests.test_dist_checkout_inside_repo_refused`** [L155-159]: `def test_dist_checkout_inside_repo_refused(self)`
- **method `ExportTests.commit_template`** [L161-167]: `def commit_template(self, files)`
- **test `ExportTests.test_template_files_copied_with_repo_filled_but_not_in_manifest`** [L169-180]: `def test_template_files_copied_with_repo_filled_but_not_in_manifest(self)`
- **test `ExportTests.test_template_may_not_replace_app_files`** [L182-185]: `def test_template_may_not_replace_app_files(self)`
- **test `ExportTests.test_owner_commands_upload_exe_only_when_built`** [L187-194]: `def test_owner_commands_upload_exe_only_when_built(self)`
- **test `ExportTests.test_execute_builds_setup_exe_embedding_the_zip`** [L197-214]: `def test_execute_builds_setup_exe_embedding_the_zip(self)` decorators: @unittest.skipUnless(build_release.find_csc(), 'csc.exe (.NET Framework 4) not available')
- **class `ReleaseTreeIsSelfContainedTests(unittest.TestCase)`** [L217-254] - The installed app contains only the runtime allow-list. Anything the app
- **test `ReleaseTreeIsSelfContainedTests.test_allow_listed_files_alone_pass_the_installer_verification`** [L222-254]: `def test_allow_listed_files_alone_pass_the_installer_verification(self)`
- **class `SetupExeSourceTests(unittest.TestCase)`** [L257-275]
- **test `SetupExeSourceTests.test_launcher_runs_install_ps1_without_admin_rights`** [L258-265]: `def test_launcher_runs_install_ps1_without_admin_rights(self)`
- **test `SetupExeSourceTests.test_dist_template_stores_files_byte_for_byte`** [L267-271]: `def test_dist_template_stores_files_byte_for_byte(self)`
- **test `SetupExeSourceTests.test_file_version_is_four_numeric_parts`** [L273-275]: `def test_file_version_is_four_numeric_parts(self)`
- **class `SigningTests(unittest.TestCase)`** [L278-315]
- **method `SigningTests.setUp`** [L279-282]: `def setUp(self)`
- **test `SigningTests.test_generate_key_outside_repo_and_sign_roundtrip`** [L284-295]: `def test_generate_key_outside_repo_and_sign_roundtrip(self)`
- **test `SigningTests.test_generate_key_refuses_path_inside_repo`** [L297-303]: `def test_generate_key_refuses_path_inside_repo(self)`
- **test `SigningTests.test_generate_key_does_not_overwrite`** [L305-309]: `def test_generate_key_does_not_overwrite(self)`
- **test `SigningTests.test_signing_with_key_inside_repo_refused`** [L311-315]: `def test_signing_with_key_inside_repo_refused(self)`

