# `tests/learning/test_learning_generation.py`

- Source: [tests/learning/test_learning_generation.py](../../../../../tests/learning/test_learning_generation.py)
- Kind: python
- Lines: 335

## Module docstring

> Offline fixtures for learning_generation; no network, fakes only.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, fingerprint` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 7, via unique basename)
- `from scholarly_translation.learning.generation import build_chapter_recap, build_request, generate_chunk, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 107, via unique basename) (inside a function)
- `from scholarly_translation.learning.planner import plan_book` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 108, via unique basename) (inside a function)
- `from scholarly_translation.learning.contracts import fixture_source, new_learner, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 109, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `dataclasses` (lines 4)
- `json` (lines 2)
- `typing` (lines 5)
- `unittest` (lines 3)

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

- none

## Classes and functions

- **class `FakeResult`** [L14-16] decorators: @dataclass
- **function `catalog`** [L19-37]: `def catalog()`
- **function `plan`** [L40-53]: `def plan()`
- **function `valid_payload`** [L56-69]: `def valid_payload(plan_id='plan-1')`
- **class `BuildRequestTests(unittest.TestCase)`** [L72-92]
- **test `BuildRequestTests.test_deterministic_and_stable_fingerprint`** [L73-80]: `def test_deterministic_and_stable_fingerprint(self)`
- **test `BuildRequestTests.test_fingerprint_changes_with_context`** [L82-86]: `def test_fingerprint_changes_with_context(self)`
- **test `BuildRequestTests.test_unknown_selected_item_rejected`** [L88-92]: `def test_unknown_selected_item_rejected(self)`
- **class `ParseResponseTests(unittest.TestCase)`** [L95-268]
- **method `ParseResponseTests.setUp`** [L96-99]: `def setUp(self)`
- **test `ParseResponseTests.test_request_contains_required_json_shape`** [L101-104]: `def test_request_contains_required_json_shape(self)`
- **test `ParseResponseTests.test_curated_complete_phrase_demonstrates_grammar_locally`** [L106-128]: `def test_curated_complete_phrase_demonstrates_grammar_locally(self)`
- **test `ParseResponseTests.test_duplicate_json_fields_and_unknown_fields_refused`** [L130-137]: `def test_duplicate_json_fields_and_unknown_fields_refused(self)`
- **test `ParseResponseTests.test_grammar_cannot_claim_arbitrary_foreign_text`** [L139-144]: `def test_grammar_cannot_claim_arbitrary_foreign_text(self)`
- **test `ParseResponseTests.test_extra_item_claim_must_match_accepted_surface`** [L146-151]: `def test_extra_item_claim_must_match_accepted_surface(self)`
- **test `ParseResponseTests.test_empty_chunk_hash_bound_to_its_plan`** [L153-161]: `def test_empty_chunk_hash_bound_to_its_plan(self)`
- **test `ParseResponseTests.test_valid_word_edit_and_recap`** [L163-168]: `def test_valid_word_edit_and_recap(self)`
- **test `ParseResponseTests.test_source_text_outside_replacement_untouched`** [L170-175]: `def test_source_text_outside_replacement_untouched(self)`
- **test `ParseResponseTests.test_unknown_unit_id_rejected`** [L177-181]: `def test_unknown_unit_id_rejected(self)`
- **test `ParseResponseTests.test_changed_original_slice_rejected`** [L183-187]: `def test_changed_original_slice_rejected(self)`
- **test `ParseResponseTests.test_heading_edit_rejected`** [L189-196]: `def test_heading_edit_rejected(self)`
- **test `ParseResponseTests.test_overlapping_edits_rejected`** [L198-204]: `def test_overlapping_edits_rejected(self)`
- **test `ParseResponseTests.test_out_of_range_span_rejected`** [L206-211]: `def test_out_of_range_span_rejected(self)`
- **test `ParseResponseTests.test_non_bmp_text_span_is_handled_as_codepoints`** [L213-224]: `def test_non_bmp_text_span_is_handled_as_codepoints(self)`
- **test `ParseResponseTests.test_unapproved_foreign_surface_rejected`** [L226-230]: `def test_unapproved_foreign_surface_rejected(self)`
- **test `ParseResponseTests.test_quota_overflow_foreign_share_rejected`** [L232-237]: `def test_quota_overflow_foreign_share_rejected(self)`
- **test `ParseResponseTests.test_ungrounded_recap_entry_dropped_not_raised`** [L239-245]: `def test_ungrounded_recap_entry_dropped_not_raised(self)`
- **test `ParseResponseTests.test_malformed_json_rejected`** [L247-249]: `def test_malformed_json_rejected(self)`
- **test `ParseResponseTests.test_refusal_text_rejected`** [L251-253]: `def test_refusal_text_rejected(self)`
- **test `ParseResponseTests.test_disallowed_warning_code_rejected`** [L255-259]: `def test_disallowed_warning_code_rejected(self)`
- **test `ParseResponseTests.test_coverage_shortfall_warning_accepted_with_sparse_edits`** [L261-268]: `def test_coverage_shortfall_warning_accepted_with_sparse_edits(self)`
- **class `GenerateChunkTests(unittest.TestCase)`** [L271-299]
- **test `GenerateChunkTests.test_calls_controlled_generate_exactly_once_and_passes_result`** [L272-281]: `def test_calls_controlled_generate_exactly_once_and_passes_result(self)`
- **test `GenerateChunkTests.test_raw_string_result_accepted`** [L283-285]: `def test_raw_string_result_accepted(self)`
- **test `GenerateChunkTests.test_truncated_result_status_raises`** [L287-292]: `def test_truncated_result_status_raises(self)`
- **test `GenerateChunkTests.test_cache_fingerprint_changes_with_catalog_version`** [L294-299]: `def test_cache_fingerprint_changes_with_catalog_version(self)`
- **class `BuildChapterRecapTests(unittest.TestCase)`** [L302-331]
- **test `BuildChapterRecapTests.test_merges_accepted_chunks_deduplicated_by_item`** [L303-313]: `def test_merges_accepted_chunks_deduplicated_by_item(self)`
- **test `BuildChapterRecapTests.test_no_items_introduced_yields_empty_recap`** [L315-324]: `def test_no_items_introduced_yields_empty_recap(self)`
- **test `BuildChapterRecapTests.test_unknown_chunk_id_rejected`** [L326-331]: `def test_unknown_chunk_id_rejected(self)`

