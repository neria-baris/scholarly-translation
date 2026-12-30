# `tests/update/test_updater.py`

- Source: [tests/update/test_updater.py](../../../../../tests/update/test_updater.py)
- Kind: python
- Lines: 367

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 9, via unique basename)
- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 10, via unique basename)
- `from scholarly_translation.update import updater` -> [scholarly_translation/update/updater.py](../../scholarly_translation/update/updater.py.md) (line 11, via unique basename)

### External (third-party)

- `tests` (lines 12)

### Standard library

- `contextlib` (lines 1, 324, 344)
- `io` (lines 2, 325, 345)
- `json` (lines 3)
- `pathlib` (lines 7)
- `tempfile` (lines 4)
- `unittest` (lines 5, 6)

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

- `V1`
- `V2`

## Classes and functions

- **function `run_cli`** [L27-31]: `def run_cli(command, root)`
- **class `Base(unittest.TestCase)`** [L34-61]
- **method `Base.setUp`** [L35-43]: `def setUp(self)`
- **method `Base.install`** [L45-49]: `def install(self, version, files)`
- **method `Base.updater`** [L51-53]: `def updater(self, transport, **kw)`
- **method `Base.transport_v2`** [L55-58]: `def transport_v2(self, files=V2, **kw)`
- **method `Base.current`** [L60-61]: `def current(self)`
- **class `StagingTests(Base)`** [L64-195]
- **test `StagingTests.test_stages_new_version_and_reuses_unchanged_files`** [L65-80]: `def test_stages_new_version_and_reuses_unchanged_files(self)`
- **test `StagingTests.test_tampered_manifest_stages_nothing`** [L82-89]: `def test_tampered_manifest_stages_nothing(self)`
- **test `StagingTests.test_tampered_file_fails_and_leaves_current_untouched`** [L91-99]: `def test_tampered_file_fails_and_leaves_current_untouched(self)`
- **test `StagingTests.test_same_size_tampered_file_fails_hash`** [L101-104]: `def test_same_size_tampered_file_fails_hash(self)`
- **test `StagingTests.test_failed_download_midway_leaves_no_staged_state`** [L106-113]: `def test_failed_download_midway_leaves_no_staged_state(self)`
- **test `StagingTests.test_truncated_download_rejected`** [L115-119]: `def test_truncated_download_rejected(self)`
- **test `StagingTests.test_bad_signature_rejected`** [L121-127]: `def test_bad_signature_rejected(self)`
- **test `StagingTests.test_downgrade_and_same_version_ignored`** [L129-137]: `def test_downgrade_and_same_version_ignored(self)`
- **test `StagingTests.test_disallowed_redirect_host_rejected`** [L139-144]: `def test_disallowed_redirect_host_rejected(self)`
- **test `StagingTests.test_allowed_redirect_host_accepted`** [L146-149]: `def test_allowed_redirect_host_accepted(self)`
- **test `StagingTests.test_min_launcher_too_new_not_staged`** [L151-155]: `def test_min_launcher_too_new_not_staged(self)`
- **test `StagingTests.test_min_launcher_is_compared_with_the_launcher_in_the_install_root`** [L157-160]: `def test_min_launcher_is_compared_with_the_launcher_in_the_install_root(self)`
- **test `StagingTests.test_withdrawn_release_is_no_longer_staged`** [L162-169]: `def test_withdrawn_release_is_no_longer_staged(self)`
- **test `StagingTests.test_requirements_change_is_flagged`** [L171-177]: `def test_requirements_change_is_flagged(self)`
- **test `StagingTests.test_requirements_unchanged_not_flagged`** [L179-181]: `def test_requirements_unchanged_not_flagged(self)`
- **test `StagingTests.test_launcher_rejects_tampering_after_staging`** [L183-190]: `def test_launcher_rejects_tampering_after_staging(self)`
- **test `StagingTests.test_launcher_rejects_wrong_key`** [L192-195]: `def test_launcher_rejects_wrong_key(self)`
- **class `UpdateDisabledTests(Base)`** [L198-235]
- **test `UpdateDisabledTests.test_disabled_checks_and_reports_but_does_not_stage`** [L199-209]: `def test_disabled_checks_and_reports_but_does_not_stage(self)`
- **test `UpdateDisabledTests.test_a_staged_update_waits_while_automatic_updates_are_off`** [L211-220]: `def test_a_staged_update_waits_while_automatic_updates_are_off(self)`
- **test `UpdateDisabledTests.test_default_on_and_setting_persists_in_data_root`** [L222-229]: `def test_default_on_and_setting_persists_in_data_root(self)`
- **test `UpdateDisabledTests.test_network_failure_is_reported_not_raised`** [L231-235]: `def test_network_failure_is_reported_not_raised(self)`
- **class `SwitchAndRollbackTests(Base)`** [L238-349]
- **method `SwitchAndRollbackTests.stage`** [L239-240]: `def stage(self)`
- **test `SwitchAndRollbackTests.test_switch_is_atomic_keeps_previous_and_clears_staged`** [L242-253]: `def test_switch_is_atomic_keeps_previous_and_clears_staged(self)`
- **test `SwitchAndRollbackTests.test_rollback_restores_previous_logs_reason_and_skips_version_next_time`** [L255-265]: `def test_rollback_restores_previous_logs_reason_and_skips_version_next_time(self)`
- **test `SwitchAndRollbackTests.test_packages_left_by_a_rolled_back_version_are_replaced`** [L267-279]: `def test_packages_left_by_a_rolled_back_version_are_replaced(self)`
- **test `SwitchAndRollbackTests.test_choose_rollback_target`** [L281-285]: `def test_choose_rollback_target(self)`
- **test `SwitchAndRollbackTests.test_rollback_without_previous_reports_failure`** [L287-290]: `def test_rollback_without_previous_reports_failure(self)`
- **test `SwitchAndRollbackTests.test_prune_keeps_current_and_previous_only`** [L292-300]: `def test_prune_keeps_current_and_previous_only(self)`
- **test `SwitchAndRollbackTests.test_reject_staged_drops_it_and_stays_current`** [L302-308]: `def test_reject_staged_drops_it_and_stays_current(self)`
- **test `SwitchAndRollbackTests.test_reject_never_deletes_the_current_or_previous_version`** [L310-321]: `def test_reject_never_deletes_the_current_or_previous_version(self)`
- **test `SwitchAndRollbackTests.test_cli_prepare_leaves_the_update_staged_while_the_app_is_running`** [L323-341]: `def test_cli_prepare_leaves_the_update_staged_while_the_app_is_running(self)`
- **test `SwitchAndRollbackTests.test_cli_prepare_prints_one_json_line`** [L343-349]: `def test_cli_prepare_prints_one_json_line(self)`
- **class `IntegrationHelpersTests(Base)`** [L352-363]
- **test `IntegrationHelpersTests.test_ui_status_none_for_dev_checkout`** [L353-356]: `def test_ui_status_none_for_dev_checkout(self)`
- **test `IntegrationHelpersTests.test_background_thread_runs_check`** [L358-363]: `def test_background_thread_runs_check(self)`

