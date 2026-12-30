# `tests/core/test_skeleton.py`

- Source: [tests/core/test_skeleton.py](../../../../../tests/core/test_skeleton.py)
- Kind: python
- Lines: 396

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.__main__ import cmd_demo, cmd_inspect, _build_document` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.provider import ConfigValidationError, MockTranslationAdapter, ProviderConfig, TranslationAdapter, UnsupportedProviderError, build_adapter` -> [scholarly_translation/models/provider.py](../../scholarly_translation/models/provider.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 21, via unique basename)
- `from scholarly_translation.core.store import deterministic_id, load_document, save_document` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 27, via unique basename)

### External (third-party)

- none

### Standard library

- `json` (lines 1)
- `os` (lines 2)
- `pathlib` (lines 8)
- `shutil` (lines 3)
- `subprocess` (lines 4)
- `sys` (lines 5)
- `tempfile` (lines 6)
- `unittest` (lines 7)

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

- `PROJECT_ROOT`

## Classes and functions

- **class `RecordValidationTests(unittest.TestCase)`** [L34-156]
- **test `RecordValidationTests.test_segment_rejects_empty_id`** [L35-44]: `def test_segment_rejects_empty_id(self)`
- **test `RecordValidationTests.test_segment_rejects_negative_span`** [L46-55]: `def test_segment_rejects_negative_span(self)`
- **test `RecordValidationTests.test_page_rejects_mismatched_parent`** [L57-67]: `def test_page_rejects_mismatched_parent(self)`
- **test `RecordValidationTests.test_document_rejects_nonpositive_version`** [L69-79]: `def test_document_rejects_nonpositive_version(self)`
- **test `RecordValidationTests.test_document_rejects_unsupported_schema_version`** [L81-91]: `def test_document_rejects_unsupported_schema_version(self)`
- **test `RecordValidationTests.test_document_rejects_bool_schema_version`** [L93-105]: `def test_document_rejects_bool_schema_version(self)`
- **test `RecordValidationTests.test_segment_rejects_span_length_mismatch`** [L107-116]: `def test_segment_rejects_span_length_mismatch(self)`
- **test `RecordValidationTests.test_document_from_dict_rejects_none_page`** [L118-130]: `def test_document_from_dict_rejects_none_page(self)`
- **test `RecordValidationTests.test_page_rejects_duplicate_segment_ids`** [L132-142]: `def test_page_rejects_duplicate_segment_ids(self)`
- **test `RecordValidationTests.test_document_rejects_duplicate_page_numbers`** [L144-156]: `def test_document_rejects_duplicate_page_numbers(self)`
- **class `DeterministicIdTests(unittest.TestCase)`** [L159-169]
- **test `DeterministicIdTests.test_same_inputs_same_id`** [L160-161]: `def test_same_inputs_same_id(self)`
- **test `DeterministicIdTests.test_different_inputs_different_id`** [L163-164]: `def test_different_inputs_different_id(self)`
- **test `DeterministicIdTests.test_no_boundary_ambiguity_across_parts`** [L166-169]: `def test_no_boundary_ambiguity_across_parts(self)`
- **class `ProviderTests(unittest.TestCase)`** [L172-227]
- **test `ProviderTests.test_default_config_is_mock_targeting_he`** [L173-176]: `def test_default_config_is_mock_targeting_he(self)`
- **test `ProviderTests.test_unknown_provider_rejected`** [L178-180]: `def test_unknown_provider_rejected(self)`
- **test `ProviderTests.test_build_adapter_returns_mock_for_mock_config`** [L182-184]: `def test_build_adapter_returns_mock_for_mock_config(self)`
- **test `ProviderTests.test_mock_output_is_marked_placeholder`** [L186-189]: `def test_mock_output_is_marked_placeholder(self)`
- **test `ProviderTests.test_unknown_model_rejected`** [L191-193]: `def test_unknown_model_rejected(self)`
- **test `ProviderTests.test_alternate_adapter_stub_satisfies_interface`** [L195-202]: `def test_alternate_adapter_stub_satisfies_interface(self)`
- **test `ProviderTests.test_config_from_dict_rejects_non_object`** [L204-206]: `def test_config_from_dict_rejects_non_object(self)`
- **test `ProviderTests.test_config_from_dict_rejects_unknown_field_without_leaking_value`** [L208-210]: `def test_config_from_dict_rejects_unknown_field_without_leaking_value(self)`
- **test `ProviderTests.test_config_from_dict_rejects_unsupported_provider`** [L212-214]: `def test_config_from_dict_rejects_unsupported_provider(self)`
- **test `ProviderTests.test_config_from_dict_rejects_unsupported_model`** [L216-218]: `def test_config_from_dict_rejects_unsupported_model(self)`
- **test `ProviderTests.test_config_from_dict_rejects_bad_field_type`** [L220-222]: `def test_config_from_dict_rejects_bad_field_type(self)`
- **test `ProviderTests.test_config_from_dict_valid_config_affects_target_language`** [L224-227]: `def test_config_from_dict_valid_config_affects_target_language(self)`
- **class `StoreRoundTripTests(unittest.TestCase)`** [L230-284]
- **method `StoreRoundTripTests.setUp`** [L231-233]: `def setUp(self)`
- **test `StoreRoundTripTests.test_save_and_load_preserves_unicode_text`** [L235-259]: `def test_save_and_load_preserves_unicode_text(self)`
- **test `StoreRoundTripTests.test_load_invalid_json_fails_clearly`** [L261-265]: `def test_load_invalid_json_fails_clearly(self)`
- **test `StoreRoundTripTests.test_load_rejects_unsupported_schema_version`** [L267-284]: `def test_load_rejects_unsupported_schema_version(self)`
- **class `CliDemoInspectTests(unittest.TestCase)`** [L287-371]
- **method `CliDemoInspectTests.setUp`** [L288-290]: `def setUp(self)`
- **test `CliDemoInspectTests.test_demo_persists_source_and_document`** [L292-298]: `def test_demo_persists_source_and_document(self)`
- **test `CliDemoInspectTests.test_rerunning_demo_preserves_ids_and_appends_usage`** [L300-312]: `def test_rerunning_demo_preserves_ids_and_appends_usage(self)`
- **test `CliDemoInspectTests.test_inspect_round_trips_exact_text`** [L314-322]: `def test_inspect_round_trips_exact_text(self)`
- **test `CliDemoInspectTests.test_inspect_cli_returns_nonzero_on_missing_file`** [L324-326]: `def test_inspect_cli_returns_nonzero_on_missing_file(self)`
- **test `CliDemoInspectTests.test_demo_source_uri_is_absolute_file_uri`** [L328-332]: `def test_demo_source_uri_is_absolute_file_uri(self)`
- **test `CliDemoInspectTests.test_demo_with_valid_config_affects_target_language`** [L334-341]: `def test_demo_with_valid_config_affects_target_language(self)`
- **test `CliDemoInspectTests.test_demo_with_invalid_config_rejects_and_writes_nothing`** [L343-351]: `def test_demo_with_invalid_config_rejects_and_writes_nothing(self)`
- **test `CliDemoInspectTests.test_demo_with_invalid_model_config_rejects_and_writes_nothing`** [L353-359]: `def test_demo_with_invalid_model_config_rejects_and_writes_nothing(self)`
- **test `CliDemoInspectTests.test_usage_log_has_explicit_cost_fields_and_no_source_text`** [L361-371]: `def test_usage_log_has_explicit_cost_fields_and_no_source_text(self)`
- **class `CliUtf8OutputTests(unittest.TestCase)`** [L374-392]
- **test `CliUtf8OutputTests.test_inspect_output_is_utf8_regardless_of_console_encoding`** [L375-392]: `def test_inspect_output_is_utf8_regardless_of_console_encoding(self)`

