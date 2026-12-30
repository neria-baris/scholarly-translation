# `tests/translate/test_long_docs_planner.py`

- Source: [tests/translate/test_long_docs_planner.py](../../../../../tests/translate/test_long_docs_planner.py)
- Kind: python
- Lines: 410

## Module docstring

> LONG-DOCS layers 3, 4 and 6: planner speed/equivalence, chapter size safety, unit policy.

## Imports

### Internal (repo files)

- `import _chapter_pipeline_reference` -> [tests/_chapter_pipeline_reference.py](../_chapter_pipeline_reference.py.md) (line 13, via sys.path edit)
- `from _long_docs_synth import configuration, synthetic_structure` -> [tests/_long_docs_synth.py](../_long_docs_synth.py.md) (line 14, via sys.path edit)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate.chapter_pipeline import ChapterPipelineError, MAX_CHAPTER_SOURCE_CHARS, fit_chapter_groups, plan_chapter, unit_policy_for` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate.glossary import new_store, propose_rule, resolve_applicable, review_rule` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 20, via unique basename)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 21, via unique basename)
- `from scholarly_translation.budget.token_counting import count_tokens` -> [scholarly_translation/budget/token_counting.py](../../scholarly_translation/budget/token_counting.py.md) (line 22, via unique basename)

### External (third-party)

- none

### Standard library

- `copy` (lines 5)
- `pathlib` (lines 9)
- `sys` (lines 6)
- `time` (lines 7)
- `unittest` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 11: `str(Path(__file__).resolve().parents[1])` -> `tests`

## Imported by

- none

## Top-level constants

- `QUALITIES`

## Classes and functions

- **function `page_groups`** [L27-34]: `def page_groups(structure)`
- **function `without_timing`** [L37-44]: `def without_timing(plan)` - The frozen reference predates the time estimate, which is derived from the
- **function `assert_plans_close`** [L47-64]: `def assert_plans_close(case, old, new, tolerance)` - Plans must have identical shape; numeric bounds may only differ by the
- **class `HeadingBoundaryTests(unittest.TestCase)`** [L67-71]
- **test `HeadingBoundaryTests.test_only_headings_are_good_places_to_cut`** [L68-71]: `def test_only_headings_are_good_places_to_cut(self)`
- **class `PlannerEquivalenceTests(unittest.TestCase)`** [L74-181]
- **method `PlannerEquivalenceTests.setUpClass`** [L76-90]: `def setUpClass(cls)` decorators: @classmethod
- **method `PlannerEquivalenceTests.configs`** [L92-98]: `def configs(self)`
- **test `PlannerEquivalenceTests.test_small_fixtures_produce_identical_plans`** [L100-114]: `def test_small_fixtures_produce_identical_plans(self)`
- **test `PlannerEquivalenceTests.test_plans_exercise_batches_groups_and_both_context_modes`** [L116-130]: `def test_plans_exercise_batches_groups_and_both_context_modes(self)`
- **test `PlannerEquivalenceTests.test_large_prompts_keep_shape_and_never_lower_bounds`** [L132-145]: `def test_large_prompts_keep_shape_and_never_lower_bounds(self)`
- **test `PlannerEquivalenceTests.test_reported_input_bound_covers_exact_count_of_sent_prompt`** [L147-158]: `def test_reported_input_bound_covers_exact_count_of_sent_prompt(self)`
- **test `PlannerEquivalenceTests.test_repartition_qa_groups_matches_reference`** [L160-171]: `def test_repartition_qa_groups_matches_reference(self)`
- **test `PlannerEquivalenceTests.test_invalid_inputs_keep_their_errors`** [L173-181]: `def test_invalid_inputs_keep_their_errors(self)`
- **class `PackFastTests(unittest.TestCase)`** [L184-211]
- **test `PackFastTests.test_wrong_optimistic_bound_is_shrunk_by_the_exact_check`** [L185-193]: `def test_wrong_optimistic_bound_is_shrunk_by_the_exact_check(self)`
- **test `PackFastTests.test_maybe_extensions_decide_exactly_like_greedy`** [L195-205]: `def test_maybe_extensions_decide_exactly_like_greedy(self)`
- **test `PackFastTests.test_single_unit_that_cannot_fit_raises`** [L207-211]: `def test_single_unit_that_cannot_fit_raises(self)`
- **class `TermResolverTests(unittest.TestCase)`** [L214-249]
- **test `TermResolverTests.test_resolver_matches_glossary_resolution_for_every_unit`** [L215-249]: `def test_resolver_matches_glossary_resolution_for_every_unit(self)`
- **class `PlannerSpeedTests(unittest.TestCase)`** [L252-286]
- **method `PlannerSpeedTests.setUpClass`** [L254-258]: `def setUpClass(cls)` decorators: @classmethod
- **test `PlannerSpeedTests.test_800k_char_50_chapter_preview_is_fast_in_every_quality`** [L260-276]: `def test_800k_char_50_chapter_preview_is_fast_in_every_quality(self)`
- **test `PlannerSpeedTests.test_whole_book_as_one_chapter_is_bounded_too`** [L278-286]: `def test_whole_book_as_one_chapter_is_bounded_too(self)`
- **class `FitChapterGroupsTests(unittest.TestCase)`** [L289-366]
- **method `FitChapterGroupsTests.setUpClass`** [L291-296]: `def setUpClass(cls)` decorators: @classmethod
- **method `FitChapterGroupsTests.run_fit`** [L298-299]: `def run_fit(self, groups, config=None, quality='fast', structure=None)`
- **test `FitChapterGroupsTests.test_small_groups_are_returned_unchanged`** [L301-304]: `def test_small_groups_are_returned_unchanged(self)`
- **test `FitChapterGroupsTests.test_oversized_group_is_split_balanced_contiguous_at_headings`** [L306-317]: `def test_oversized_group_is_split_balanced_contiguous_at_headings(self)`
- **test `FitChapterGroupsTests.test_groups_are_never_merged_or_reordered_and_each_unit_appears_once`** [L319-328]: `def test_groups_are_never_merged_or_reordered_and_each_unit_appears_once(self)`
- **test `FitChapterGroupsTests.test_unit_dicts_are_split_as_dicts`** [L330-334]: `def test_unit_dicts_are_split_as_dicts(self)`
- **test `FitChapterGroupsTests.test_group_whose_full_source_exceeds_model_context_is_split_until_it_fits`** [L336-347]: `def test_group_whose_full_source_exceeds_model_context_is_split_until_it_fits(self)`
- **test `FitChapterGroupsTests.test_qa_context_also_bounds_the_chapter`** [L349-357]: `def test_qa_context_also_bounds_the_chapter(self)`
- **test `FitChapterGroupsTests.test_cjk_style_many_small_units_still_split_by_size`** [L359-366]: `def test_cjk_style_many_small_units_still_split_by_size(self)`
- **class `UnitPolicyTests(unittest.TestCase)`** [L369-406]
- **test `UnitPolicyTests.test_default_and_large_output_models_keep_default_units`** [L370-372]: `def test_default_and_large_output_models_keep_default_units(self)`
- **test `UnitPolicyTests.test_small_output_model_gets_a_smaller_unit_policy`** [L374-382]: `def test_small_output_model_gets_a_smaller_unit_policy(self)`
- **test `UnitPolicyTests.test_policy_makes_units_plannable_where_default_units_cannot_fit`** [L384-397]: `def test_policy_makes_units_plannable_where_default_units_cannot_fit(self)`
- **test `UnitPolicyTests.test_default_policy_leaves_structure_untouched`** [L399-402]: `def test_default_policy_leaves_structure_untouched(self)`
- **test `UnitPolicyTests.test_tiny_output_limit_gets_floor_policy_not_an_advance_refusal`** [L404-406]: `def test_tiny_output_limit_gets_floor_policy_not_an_advance_refusal(self)`

