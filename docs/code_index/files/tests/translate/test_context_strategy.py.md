# `tests/translate/test_context_strategy.py`

- Source: [tests/translate/test_context_strategy.py](../../../../../tests/translate/test_context_strategy.py)
- Kind: python
- Lines: 590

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
- `from scholarly_translation.translate.translation import TranslationRequestError, build_context, build_translation_request, build_whole_chapter_translation_request, compute_cache_key, run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 24, via unique basename)
- `from scholarly_translation.budget import token_counting` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 187, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import text_hash` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 348, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 567, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 15, 16)

### Standard library

- `copy` (lines 526, 544)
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

- **function `_human_decision`** [L34-38]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_lines_pdf`** [L41-50]: `def _build_lines_pdf(path, lines) -> None`
- **function `_build_pages_pdf`** [L53-63]: `def _build_pages_pdf(path, pages) -> None`
- **function `_single_page_structure`** [L66-74]: `def _single_page_structure(tmp_path, lines, unit_policy=None)`
- **function `_two_page_structure`** [L77-86]: `def _two_page_structure(tmp_path, pages, unit_policy=None)`
- **function `_units_by_text_prefix`** [L103-104]: `def _units_by_text_prefix(structure)`
- **function `_whole_chapter_token_budget`** [L107-117]: `def _whole_chapter_token_budget(structure, target)` - Exact real-token-counted size of ``target``'s enclosing chapter span.
- **function `_target_plus_one_neighbor_each_side_budget`** [L120-123]: `def _target_plus_one_neighbor_each_side_budget(units)` - Exactly enough real-token budget for target + Beta + Delta, no more.
- **function `_headroom_fraction_for_budget`** [L140-141]: `def _headroom_fraction_for_budget(desired_context_budget, usable=_LARGE_USABLE_CONTEXT_TOKENS)`
- **class `ChapterLookupTests(unittest.TestCase)`** [L144-191] - Pure context_strategy behavior, independent of translation.py.
- **method `ChapterLookupTests.setUp`** [L147-152]: `def setUp(self)`
- **method `ChapterLookupTests.tearDown`** [L154-155]: `def tearDown(self)`
- **test `ChapterLookupTests.test_enclosing_chapter_found_for_body_unit`** [L157-162]: `def test_enclosing_chapter_found_for_body_unit(self)`
- **test `ChapterLookupTests.test_flat_document_without_chapter_node_degrades_gracefully`** [L164-177]: `def test_flat_document_without_chapter_node_degrades_gracefully(self)`
- **test `ChapterLookupTests.test_chapter_span_covers_every_body_node_until_document_end`** [L179-183]: `def test_chapter_span_covers_every_body_node_until_document_end(self)`
- **test `ChapterLookupTests.test_estimate_tokens_uses_real_token_counting_upper_bound_not_a_word_heuristic`** [L185-191]: `def test_estimate_tokens_uses_real_token_counting_upper_bound_not_a_word_heuristic(self)`
- **class `ModelAwareBudgetingTests(unittest.TestCase)`** [L194-261] - Two different ModelCapabilities sizes over the same structure/unit
- **method `ModelAwareBudgetingTests.setUp`** [L198-204]: `def setUp(self)`
- **method `ModelAwareBudgetingTests.tearDown`** [L206-207]: `def tearDown(self)`
- **method `ModelAwareBudgetingTests._capabilities`** [L209-210]: `def _capabilities(self, usable_context_tokens)`
- **test `ModelAwareBudgetingTests.test_large_budget_uses_whole_chapter_small_budget_falls_back`** [L212-238]: `def test_large_budget_uses_whole_chapter_small_budget_falls_back(self)`
- **test `ModelAwareBudgetingTests.test_bounded_fallback_expands_to_fit_available_budget`** [L240-256]: `def test_bounded_fallback_expands_to_fit_available_budget(self)`
- **test `ModelAwareBudgetingTests.test_no_capabilities_keeps_exact_legacy_one_neighbor_each_side`** [L258-261]: `def test_no_capabilities_keeps_exact_legacy_one_neighbor_each_side(self)`
- **class `OriginalSourceOverSummaryTests(unittest.TestCase)`** [L264-298]
- **method `OriginalSourceOverSummaryTests.setUp`** [L265-270]: `def setUp(self)`
- **method `OriginalSourceOverSummaryTests.tearDown`** [L272-273]: `def tearDown(self)`
- **test `OriginalSourceOverSummaryTests.test_whole_chapter_context_is_literal_concatenated_node_text`** [L275-298]: `def test_whole_chapter_context_is_literal_concatenated_node_text(self)`
- **class `LayeredPromptTests(unittest.TestCase)`** [L301-362] - Style / glossary-decisions / local-state (plus target vs context)
- **method `LayeredPromptTests.setUp`** [L305-311]: `def setUp(self)`
- **method `LayeredPromptTests.tearDown`** [L313-314]: `def tearDown(self)`
- **test `LayeredPromptTests.test_five_labelled_sections_present_and_ordered`** [L316-331]: `def test_five_labelled_sections_present_and_ordered(self)`
- **test `LayeredPromptTests.test_target_and_context_are_independently_recoverable`** [L333-362]: `def test_target_and_context_are_independently_recoverable(self)`
- **class `WholeChapterTranslationModeTests(unittest.TestCase)`** [L365-431]
- **method `WholeChapterTranslationModeTests.setUp`** [L366-373]: `def setUp(self)`
- **method `WholeChapterTranslationModeTests.tearDown`** [L375-376]: `def tearDown(self)`
- **test `WholeChapterTranslationModeTests.test_whole_chapter_mode_is_distinct_from_default_semantic_unit_mode`** [L378-396]: `def test_whole_chapter_mode_is_distinct_from_default_semantic_unit_mode(self)`
- **test `WholeChapterTranslationModeTests.test_whole_chapter_mode_is_not_the_default`** [L398-405]: `def test_whole_chapter_mode_is_not_the_default(self)`
- **test `WholeChapterTranslationModeTests.test_whole_chapter_mode_requires_capabilities_and_a_chapter`** [L407-411]: `def test_whole_chapter_mode_requires_capabilities_and_a_chapter(self)`
- **test `WholeChapterTranslationModeTests.test_whole_chapter_mode_refuses_a_chapter_too_large_for_the_budget`** [L413-419]: `def test_whole_chapter_mode_refuses_a_chapter_too_large_for_the_budget(self)`
- **test `WholeChapterTranslationModeTests.test_whole_chapter_mode_runs_through_run_translation`** [L421-431]: `def test_whole_chapter_mode_runs_through_run_translation(self)`
- **class `PageBoundaryContextTests(unittest.TestCase)`** [L434-461]
- **test `PageBoundaryContextTests.test_whole_chapter_context_crosses_a_pdf_page_boundary`** [L435-461]: `def test_whole_chapter_context_crosses_a_pdf_page_boundary(self)`
- **class `CacheProvenanceCompatibilityTests(unittest.TestCase)`** [L464-586]
- **method `CacheProvenanceCompatibilityTests.setUp`** [L465-471]: `def setUp(self)`
- **method `CacheProvenanceCompatibilityTests.tearDown`** [L473-474]: `def tearDown(self)`
- **test `CacheProvenanceCompatibilityTests.test_context_policy_version_and_mode_are_recorded_and_change_cache_key`** [L476-492]: `def test_context_policy_version_and_mode_are_recorded_and_change_cache_key(self)`
- **test `CacheProvenanceCompatibilityTests.test_pre_session_d_compute_cache_key_callers_still_work`** [L494-508]: `def test_pre_session_d_compute_cache_key_callers_still_work(self)`
- **test `CacheProvenanceCompatibilityTests.test_unrelated_chapter_text_elsewhere_does_not_invalidate_cache`** [L510-534]: `def test_unrelated_chapter_text_elsewhere_does_not_invalidate_cache(self)` - Session D invalidation rule: a unit's cache key depends only on the
- **test `CacheProvenanceCompatibilityTests.test_whole_chapter_context_fingerprint_does_change_when_included_text_changes`** [L536-586]: `def test_whole_chapter_context_fingerprint_does_change_when_included_text_changes(self)` - By contrast, once a node *is* actually sent as context

