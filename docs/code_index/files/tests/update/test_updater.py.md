# `tests/update/test_updater.py`

- Source: [tests/update/test_updater.py](../../../../../tests/update/test_updater.py)
- Kind: python
- Lines: 319

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import app_paths` -> [scholarly_translation/app_paths.py](../../scholarly_translation/app_paths.py.md) (line 7, via unique basename)
- `from scholarly_translation.update import manifest` -> [scholarly_translation/update/manifest.py](../../scholarly_translation/update/manifest.py.md) (line 8, via unique basename)
- `from scholarly_translation.update import updater` -> [scholarly_translation/update/updater.py](../../scholarly_translation/update/updater.py.md) (line 9, via unique basename)

### External (third-party)

- `tests` (lines 10)

### Standard library

- `contextlib` (lines 276, 296)
- `io` (lines 277, 297)
- `json` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 2)
- `unittest` (lines 3, 4)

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

- **class `Base(unittest.TestCase)`** [L25-52]
- **method `Base.setUp`** [L26-34]: `def setUp(self)`
- **method `Base.install`** [L36-40]: `def install(self, version, files)`
- **method `Base.updater`** [L42-44]: `def updater(self, transport, **kw)`
- **method `Base.transport_v2`** [L46-49]: `def transport_v2(self, files=V2, **kw)`
- **method `Base.current`** [L51-52]: `def current(self)`
- **class `StagingTests(Base)`** [L55-172]
- **test `StagingTests.test_stages_new_version_and_reuses_unchanged_files`** [L56-71]: `def test_stages_new_version_and_reuses_unchanged_files(self)`
- **test `StagingTests.test_tampered_manifest_stages_nothing`** [L73-80]: `def test_tampered_manifest_stages_nothing(self)`
- **test `StagingTests.test_tampered_file_fails_and_leaves_current_untouched`** [L82-90]: `def test_tampered_file_fails_and_leaves_current_untouched(self)`
- **test `StagingTests.test_same_size_tampered_file_fails_hash`** [L92-95]: `def test_same_size_tampered_file_fails_hash(self)`
- **test `StagingTests.test_failed_download_midway_leaves_no_staged_state`** [L97-104]: `def test_failed_download_midway_leaves_no_staged_state(self)`
- **test `StagingTests.test_truncated_download_rejected`** [L106-110]: `def test_truncated_download_rejected(self)`
- **test `StagingTests.test_bad_signature_rejected`** [L112-118]: `def test_bad_signature_rejected(self)`
- **test `StagingTests.test_downgrade_and_same_version_ignored`** [L120-128]: `def test_downgrade_and_same_version_ignored(self)`
- **test `StagingTests.test_disallowed_redirect_host_rejected`** [L130-135]: `def test_disallowed_redirect_host_rejected(self)`
- **test `StagingTests.test_allowed_redirect_host_accepted`** [L137-140]: `def test_allowed_redirect_host_accepted(self)`
- **test `StagingTests.test_min_launcher_too_new_not_staged`** [L142-146]: `def test_min_launcher_too_new_not_staged(self)`
- **test `StagingTests.test_requirements_change_is_flagged`** [L148-154]: `def test_requirements_change_is_flagged(self)`
- **test `StagingTests.test_requirements_unchanged_not_flagged`** [L156-158]: `def test_requirements_unchanged_not_flagged(self)`
- **test `StagingTests.test_launcher_rejects_tampering_after_staging`** [L160-167]: `def test_launcher_rejects_tampering_after_staging(self)`
- **test `StagingTests.test_launcher_rejects_wrong_key`** [L169-172]: `def test_launcher_rejects_wrong_key(self)`
- **class `UpdateDisabledTests(Base)`** [L175-201]
- **test `UpdateDisabledTests.test_disabled_checks_and_reports_but_does_not_stage`** [L176-186]: `def test_disabled_checks_and_reports_but_does_not_stage(self)`
- **test `UpdateDisabledTests.test_default_on_and_setting_persists_in_data_root`** [L188-195]: `def test_default_on_and_setting_persists_in_data_root(self)`
- **test `UpdateDisabledTests.test_network_failure_is_reported_not_raised`** [L197-201]: `def test_network_failure_is_reported_not_raised(self)`
- **class `SwitchAndRollbackTests(Base)`** [L204-301]
- **method `SwitchAndRollbackTests.stage`** [L205-206]: `def stage(self)`
- **test `SwitchAndRollbackTests.test_switch_is_atomic_keeps_previous_and_clears_staged`** [L208-219]: `def test_switch_is_atomic_keeps_previous_and_clears_staged(self)`
- **test `SwitchAndRollbackTests.test_rollback_restores_previous_logs_reason_and_skips_version_next_time`** [L221-231]: `def test_rollback_restores_previous_logs_reason_and_skips_version_next_time(self)`
- **test `SwitchAndRollbackTests.test_choose_rollback_target`** [L233-237]: `def test_choose_rollback_target(self)`
- **test `SwitchAndRollbackTests.test_rollback_without_previous_reports_failure`** [L239-242]: `def test_rollback_without_previous_reports_failure(self)`
- **test `SwitchAndRollbackTests.test_prune_keeps_current_and_previous_only`** [L244-252]: `def test_prune_keeps_current_and_previous_only(self)`
- **test `SwitchAndRollbackTests.test_reject_staged_drops_it_and_stays_current`** [L254-260]: `def test_reject_staged_drops_it_and_stays_current(self)`
- **test `SwitchAndRollbackTests.test_reject_never_deletes_the_current_or_previous_version`** [L262-273]: `def test_reject_never_deletes_the_current_or_previous_version(self)`
- **test `SwitchAndRollbackTests.test_cli_prepare_leaves_the_update_staged_while_the_app_is_running`** [L275-293]: `def test_cli_prepare_leaves_the_update_staged_while_the_app_is_running(self)`
- **test `SwitchAndRollbackTests.test_cli_prepare_prints_one_json_line`** [L295-301]: `def test_cli_prepare_prints_one_json_line(self)`
- **class `IntegrationHelpersTests(Base)`** [L304-315]
- **test `IntegrationHelpersTests.test_ui_status_none_for_dev_checkout`** [L305-308]: `def test_ui_status_none_for_dev_checkout(self)`
- **test `IntegrationHelpersTests.test_background_thread_runs_check`** [L310-315]: `def test_background_thread_runs_check(self)`

