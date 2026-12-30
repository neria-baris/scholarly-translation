# `tests/translate/test_context_strategy.py`

- Source: [tests/translate/test_context_strategy.py](../../../../../tests/translate/test_context_strategy.py)
- Kind: python
- Lines: 517

## Module docstring

> Session D: semantic-unit, chapter-aware translation context strategy.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import context_strategy` -> [scholarly_translation/translate/context_strategy.py](../../scholarly_translation/translate/context_strategy.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 19, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 20, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 21, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 22, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 23, via unique basename)
- `from scholarly_translation.translate.translation import build_translation_request, compute_cache_key` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 24, via unique basename)
- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 183, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import text_hash` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 344, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 494, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 15, 16)

### Standard library

- `copy` (lines 453, 471)
- `pathlib` (lines 13)
- `tempfile` (lines 11)
- `unittest` (lines 12)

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

- `CHAPTER_LINES`
- `_LARGE_USABLE_CONTEXT_TOKENS`

## Classes and functions

- **function `_human_decision`** [L30-34]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_lines_pdf`** [L37-46]: `def _build_lines_pdf(path, lines) -> None`
- **function `_build_pages_pdf`** [L49-59]: `def _build_pages_pdf(path, pages) -> None`
- **function `_single_page_structure`** [L62-70]: `def _single_page_structure(tmp_path, lines, unit_policy=None)`
- **function `_two_page_structure`** [L73-82]: `def _two_page_structure(tmp_path, pages, unit_policy=None)`
- **function `_units_by_text_prefix`** [L99-100]: `def _units_by_text_prefix(structure)`
- **function `_whole_chapter_token_budget`** [L103-113]: `def _whole_chapter_token_budget(structure, target)` - Exact real-token-counted size of ``target``'s enclosing chapter span.
- **function `_target_plus_one_neighbor_each_side_budget`** [L116-119]: `def _target_plus_one_neighbor_each_side_budget(units)` - Exactly enough real-token budget for target + Beta + Delta, no more.
- **function `_headroom_fraction_for_budget`** [L136-137]: `def _headroom_fraction_for_budget(desired_context_budget, usable=_LARGE_USABLE_CONTEXT_TOKENS)`
- **class `ChapterLookupTests(unittest.TestCase)`** [L140-187] - Pure context_strategy behavior, independent of translation.py.
- **method `ChapterLookupTests.setUp`** [L143-148]: `def setUp(self)`
- **method `ChapterLookupTests.tearDown`** [L150-151]: `def tearDown(self)`
- **test `ChapterLookupTests.test_enclosing_chapter_found_for_body_unit`** [L153-158]: `def test_enclosing_chapter_found_for_body_unit(self)`
- **test `ChapterLookupTests.test_flat_document_without_chapter_node_degrades_gracefully`** [L160-173]: `def test_flat_document_without_chapter_node_degrades_gracefully(self)`
- **test `ChapterLookupTests.test_chapter_span_covers_every_body_node_until_document_end`** [L175-179]: `def test_chapter_span_covers_every_body_node_until_document_end(self)`
- **test `ChapterLookupTests.test_estimate_tokens_uses_real_token_counting_upper_bound_not_a_word_heuristic`** [L181-187]: `def test_estimate_tokens_uses_real_token_counting_upper_bound_not_a_word_heuristic(self)`
- **class `ModelAwareBudgetingTests(unittest.TestCase)`** [L190-257] - Two different ModelCapabilities sizes over the same structure/unit
- **method `ModelAwareBudgetingTests.setUp`** [L194-200]: `def setUp(self)`
- **method `ModelAwareBudgetingTests.tearDown`** [L202-203]: `def tearDown(self)`
- **method `ModelAwareBudgetingTests._capabilities`** [L205-206]: `def _capabilities(self, usable_context_tokens)`
- **test `ModelAwareBudgetingTests.test_large_budget_uses_whole_chapter_small_budget_falls_back`** [L208-234]: `def test_large_budget_uses_whole_chapter_small_budget_falls_back(self)`
- **test `ModelAwareBudgetingTests.test_bounded_fallback_expands_to_fit_available_budget`** [L236-252]: `def test_bounded_fallback_expands_to_fit_available_budget(self)`
- **test `ModelAwareBudgetingTests.test_no_capabilities_keeps_exact_legacy_one_neighbor_each_side`** [L254-257]: `def test_no_capabilities_keeps_exact_legacy_one_neighbor_each_side(self)`
- **class `OriginalSourceOverSummaryTests(unittest.TestCase)`** [L260-294]
- **method `OriginalSourceOverSummaryTests.setUp`** [L261-266]: `def setUp(self)`
- **method `OriginalSourceOverSummaryTests.tearDown`** [L268-269]: `def tearDown(self)`
- **test `OriginalSourceOverSummaryTests.test_whole_chapter_context_is_literal_concatenated_node_text`** [L271-294]: `def test_whole_chapter_context_is_literal_concatenated_node_text(self)`
- **class `LayeredPromptTests(unittest.TestCase)`** [L297-358] - Style / glossary-decisions / local-state (plus target vs context)
- **method `LayeredPromptTests.setUp`** [L301-307]: `def setUp(self)`
- **method `LayeredPromptTests.tearDown`** [L309-310]: `def tearDown(self)`
- **test `LayeredPromptTests.test_five_labelled_sections_present_and_ordered`** [L312-327]: `def test_five_labelled_sections_present_and_ordered(self)`
- **test `LayeredPromptTests.test_target_and_context_are_independently_recoverable`** [L329-358]: `def test_target_and_context_are_independently_recoverable(self)`
- **class `PageBoundaryContextTests(unittest.TestCase)`** [L361-388]
- **test `PageBoundaryContextTests.test_whole_chapter_context_crosses_a_pdf_page_boundary`** [L362-388]: `def test_whole_chapter_context_crosses_a_pdf_page_boundary(self)`
- **class `CacheProvenanceCompatibilityTests(unittest.TestCase)`** [L391-513]
- **method `CacheProvenanceCompatibilityTests.setUp`** [L392-398]: `def setUp(self)`
- **method `CacheProvenanceCompatibilityTests.tearDown`** [L400-401]: `def tearDown(self)`
- **test `CacheProvenanceCompatibilityTests.test_context_policy_version_and_mode_are_recorded_and_change_cache_key`** [L403-419]: `def test_context_policy_version_and_mode_are_recorded_and_change_cache_key(self)`
- **test `CacheProvenanceCompatibilityTests.test_pre_session_d_compute_cache_key_callers_still_work`** [L421-435]: `def test_pre_session_d_compute_cache_key_callers_still_work(self)`
- **test `CacheProvenanceCompatibilityTests.test_unrelated_chapter_text_elsewhere_does_not_invalidate_cache`** [L437-461]: `def test_unrelated_chapter_text_elsewhere_does_not_invalidate_cache(self)` - Session D invalidation rule: a unit's cache key depends only on the
- **test `CacheProvenanceCompatibilityTests.test_whole_chapter_context_fingerprint_does_change_when_included_text_changes`** [L463-513]: `def test_whole_chapter_context_fingerprint_does_change_when_included_text_changes(self)` - By contrast, once a node *is* actually sent as context

