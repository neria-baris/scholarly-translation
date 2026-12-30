# `tests/learning/test_learning_generation.py`

- Source: [tests/learning/test_learning_generation.py](../../../../../tests/learning/test_learning_generation.py)
- Kind: python
- Lines: 306

## Module docstring

> Offline fixtures for learning_generation; no network, fakes only.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, fingerprint` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 5, via unique basename)
- `from scholarly_translation.learning.generation import build_chapter_recap, build_request, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 6, via unique basename)
- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 99, via unique basename) (inside a function)
- `from scholarly_translation.learning.planner import plan_book` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 100, via unique basename) (inside a function)
- `from scholarly_translation.learning.contracts import new_learner, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 101, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 102)

### Standard library

- `json` (lines 2)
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

- **function `catalog`** [L11-29]: `def catalog()`
- **function `plan`** [L32-45]: `def plan()`
- **function `valid_payload`** [L48-61]: `def valid_payload(plan_id='plan-1')`
- **class `BuildRequestTests(unittest.TestCase)`** [L64-84]
- **test `BuildRequestTests.test_deterministic_and_stable_fingerprint`** [L65-72]: `def test_deterministic_and_stable_fingerprint(self)`
- **test `BuildRequestTests.test_fingerprint_changes_with_context`** [L74-78]: `def test_fingerprint_changes_with_context(self)`
- **test `BuildRequestTests.test_unknown_selected_item_rejected`** [L80-84]: `def test_unknown_selected_item_rejected(self)`
- **class `ParseResponseTests(unittest.TestCase)`** [L87-261]
- **method `ParseResponseTests.setUp`** [L88-91]: `def setUp(self)`
- **test `ParseResponseTests.test_request_contains_required_json_shape`** [L93-96]: `def test_request_contains_required_json_shape(self)`
- **test `ParseResponseTests.test_curated_complete_phrase_demonstrates_grammar_locally`** [L98-121]: `def test_curated_complete_phrase_demonstrates_grammar_locally(self)`
- **test `ParseResponseTests.test_duplicate_json_fields_and_unknown_fields_refused`** [L123-130]: `def test_duplicate_json_fields_and_unknown_fields_refused(self)`
- **test `ParseResponseTests.test_grammar_cannot_claim_arbitrary_foreign_text`** [L132-137]: `def test_grammar_cannot_claim_arbitrary_foreign_text(self)`
- **test `ParseResponseTests.test_extra_item_claim_must_match_accepted_surface`** [L139-144]: `def test_extra_item_claim_must_match_accepted_surface(self)`
- **test `ParseResponseTests.test_empty_chunk_hash_bound_to_its_plan`** [L146-154]: `def test_empty_chunk_hash_bound_to_its_plan(self)`
- **test `ParseResponseTests.test_valid_word_edit_and_recap`** [L156-161]: `def test_valid_word_edit_and_recap(self)`
- **test `ParseResponseTests.test_source_text_outside_replacement_untouched`** [L163-168]: `def test_source_text_outside_replacement_untouched(self)`
- **test `ParseResponseTests.test_unknown_unit_id_rejected`** [L170-174]: `def test_unknown_unit_id_rejected(self)`
- **test `ParseResponseTests.test_changed_original_slice_rejected`** [L176-180]: `def test_changed_original_slice_rejected(self)`
- **test `ParseResponseTests.test_heading_edit_rejected`** [L182-189]: `def test_heading_edit_rejected(self)`
- **test `ParseResponseTests.test_overlapping_edits_rejected`** [L191-197]: `def test_overlapping_edits_rejected(self)`
- **test `ParseResponseTests.test_out_of_range_span_rejected`** [L199-204]: `def test_out_of_range_span_rejected(self)`
- **test `ParseResponseTests.test_non_bmp_text_span_is_handled_as_codepoints`** [L206-217]: `def test_non_bmp_text_span_is_handled_as_codepoints(self)`
- **test `ParseResponseTests.test_unapproved_foreign_surface_rejected`** [L219-223]: `def test_unapproved_foreign_surface_rejected(self)`
- **test `ParseResponseTests.test_quota_overflow_foreign_share_rejected`** [L225-230]: `def test_quota_overflow_foreign_share_rejected(self)`
- **test `ParseResponseTests.test_ungrounded_recap_entry_dropped_not_raised`** [L232-238]: `def test_ungrounded_recap_entry_dropped_not_raised(self)`
- **test `ParseResponseTests.test_malformed_json_rejected`** [L240-242]: `def test_malformed_json_rejected(self)`
- **test `ParseResponseTests.test_refusal_text_rejected`** [L244-246]: `def test_refusal_text_rejected(self)`
- **test `ParseResponseTests.test_disallowed_warning_code_rejected`** [L248-252]: `def test_disallowed_warning_code_rejected(self)`
- **test `ParseResponseTests.test_coverage_shortfall_warning_accepted_with_sparse_edits`** [L254-261]: `def test_coverage_shortfall_warning_accepted_with_sparse_edits(self)`
- **class `RequestIdentityTests(unittest.TestCase)`** [L264-270]
- **test `RequestIdentityTests.test_cache_fingerprint_changes_with_catalog_version`** [L265-270]: `def test_cache_fingerprint_changes_with_catalog_version(self)`
- **class `BuildChapterRecapTests(unittest.TestCase)`** [L273-302]
- **test `BuildChapterRecapTests.test_merges_accepted_chunks_deduplicated_by_item`** [L274-284]: `def test_merges_accepted_chunks_deduplicated_by_item(self)`
- **test `BuildChapterRecapTests.test_no_items_introduced_yields_empty_recap`** [L286-295]: `def test_no_items_introduced_yields_empty_recap(self)`
- **test `BuildChapterRecapTests.test_unknown_chunk_id_rejected`** [L297-302]: `def test_unknown_chunk_id_rejected(self)`

