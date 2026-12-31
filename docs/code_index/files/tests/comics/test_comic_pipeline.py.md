# `tests/comics/test_comic_pipeline.py`

- Source: [tests/comics/test_comic_pipeline.py](../../../../../tests/comics/test_comic_pipeline.py)
- Kind: python
- Lines: 730

## Module docstring

> COMIC pipeline (audit/contracts/comic_translation.md): input loading, mock end-to-end,
> resume without resend, overflow shortening, failure isolation and automatic retry.
> Offline: detection/typesetting are stubs, models are fake adapters.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import pipeline` -> [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md) (line 20, via unique basename)
- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 21, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 22, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 298, via unique basename) (inside a function)
- `from scholarly_translation.budget.runtime_controls import ControlStore, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 568, via unique basename) (inside a function)
- `from scholarly_translation.comics import model` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 642, via unique basename) (inside a function)
- `from scholarly_translation.comics import model` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 696, via unique basename) (inside a function)
- `from scholarly_translation.core import target_languages` -> [scholarly_translation/core/target_languages.py](../../scholarly_translation/core/target_languages.py.md) (line 704, via unique basename) (inside a function)

### External (third-party)

- `PIL` (lines 17)
- `pypdfium2` (lines 243)
- `reportlab` (lines 18)
- `tests` (lines 23)

### Standard library

- `__future__` (lines 4)
- `contextlib` (lines 138, 158, 174, 183, 270)
- `hashlib` (lines 6)
- `io` (lines 7)
- `json` (lines 8)
- `pathlib` (lines 13)
- `re` (lines 9)
- `tempfile` (lines 10)
- `types` (lines 14)
- `unittest` (lines 11, 15)
- `zipfile` (lines 12)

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

- `CONFIG`

## Classes and functions

- **function `png`** [L33-36]: `def png(image)`
- **function `stub_stages`** [L39-68]: `def stub_stages(limit=1000, calls=None)` - Two fixed candidates per page, a capacity/fit that overflows beyond ``limit`` characters.
- **class `FakeConfigured`** [L71-119] - A 'real' provider stand-in: metered completed results, valid JSON derived from the prompt.
- **method `FakeConfigured.__init__`** [L74-82]: `def __init__(self, bad_recognitions=0, transport_failures=0, translation_text=None, review=None, correction='תיקון מלא', reading=None)`
- **method `FakeConfigured.kind`** [L84-89]: `def kind(self, text)`
- **method `FakeConfigured.generate`** [L91-119]: `def generate(self, prompt, model)`
- **class `TempCase(unittest.TestCase)`** [L122-133]
- **method `TempCase.setUp`** [L123-126]: `def setUp(self)`
- **method `TempCase.write_pages`** [L128-133]: `def write_pages(self, folder, names=('1.png', '2.png'), scale=0.4)`
- **class `InputTests(TempCase)`** [L136-201]
- **method `InputTests.names`** [L137-140]: `def names(self, path, stack=None)`
- **test `InputTests.test_natural_sort_folder_ignores_other_files`** [L142-145]: `def test_natural_sort_folder_ignores_other_files(self)`
- **test `InputTests.test_single_image`** [L147-149]: `def test_single_image(self)`
- **test `InputTests.test_cbz_in_memory_with_traversal_and_junk_ignored`** [L151-165]: `def test_cbz_in_memory_with_traversal_and_junk_ignored(self)`
- **test `InputTests.test_pdf_pages_rendered`** [L167-180]: `def test_pdf_pages_rendered(self)`
- **test `InputTests.test_bad_inputs`** [L182-190]: `def test_bad_inputs(self)`
- **test `InputTests.test_pages_spec`** [L192-201]: `def test_pages_spec(self)`
- **class `MockEndToEndTests(TempCase)`** [L204-282]
- **test `MockEndToEndTests.test_outputs_and_valid_comic`** [L205-240]: `def test_outputs_and_valid_comic(self)`
- **test `MockEndToEndTests.test_long_comic_pdf_holds_every_page`** [L242-251]: `def test_long_comic_pdf_holds_every_page(self)`
- **test `MockEndToEndTests.test_pages_subset_keeps_numbering`** [L253-258]: `def test_pages_subset_keeps_numbering(self)`
- **test `MockEndToEndTests.test_notebook_read_at_start_and_written`** [L260-267]: `def test_notebook_read_at_start_and_written(self)`
- **test `MockEndToEndTests.test_cli_runs_and_prints_ascii`** [L269-277]: `def test_cli_runs_and_prints_ascii(self)`
- **test `MockEndToEndTests.test_configured_needs_a_config`** [L279-282]: `def test_configured_needs_a_config(self)`
- **class `ConfiguredTests(TempCase)`** [L285-561]
- **method `ConfiguredTests.setUp`** [L286-290]: `def setUp(self)`
- **method `ConfiguredTests.run_comic`** [L292-295]: `def run_comic(self, model, out='out', stages=None, **extra)`
- **method `ConfiguredTests.status`** [L297-304]: `def status(self)`
- **method `ConfiguredTests.issue`** [L307-309]: `def issue(label, category='over_literal', severity='MINOR', span='', fix='תיקון', source_span='x')` decorators: @staticmethod
- **test `ConfiguredTests.test_span_found_is_replaced_without_a_call_then_rechecked`** [L311-321]: `def test_span_found_is_replaced_without_a_call_then_rechecked(self)`
- **test `ConfiguredTests.test_missing_span_goes_to_one_correction_call`** [L323-330]: `def test_missing_span_goes_to_one_correction_call(self)`
- **test `ConfiguredTests.test_review_suggestions_rule`** [L332-340]: `def test_review_suggestions_rule(self)`
- **test `ConfiguredTests.test_doubtful_source_is_reread_and_retranslated`** [L342-352]: `def test_doubtful_source_is_reread_and_retranslated(self)`
- **test `ConfiguredTests.test_review_unit_sizes`** [L354-361]: `def test_review_unit_sizes(self)`
- **test `ConfiguredTests.test_catalogue_specs_build_a_configuration`** [L363-370]: `def test_catalogue_specs_build_a_configuration(self)`
- **test `ConfiguredTests.test_rerun_makes_no_new_calls`** [L372-380]: `def test_rerun_makes_no_new_calls(self)`
- **test `ConfiguredTests.test_overflow_triggers_exactly_one_shorten_call`** [L382-391]: `def test_overflow_triggers_exactly_one_shorten_call(self)`
- **test `ConfiguredTests.test_overflow_that_remains_is_reported`** [L393-400]: `def test_overflow_that_remains_is_reported(self)`
- **test `ConfiguredTests.test_failing_validator_fails_one_page_only`** [L402-419]: `def test_failing_validator_fails_one_page_only(self)`
- **test `ConfiguredTests.test_cheap_failure_is_retried_automatically`** [L421-429]: `def test_cheap_failure_is_retried_automatically(self)`
- **test `ConfiguredTests.test_killed_run_resumes_and_keeps_the_lost_call_on_the_account`** [L431-445]: `def test_killed_run_resumes_and_keeps_the_lost_call_on_the_account(self)`
- **test `ConfiguredTests.test_lost_call_that_may_have_cost_a_dollar_waits_for_a_person`** [L447-457]: `def test_lost_call_that_may_have_cost_a_dollar_waits_for_a_person(self)`
- **test `ConfiguredTests.test_unexpected_adapter_error_is_one_failed_attempt`** [L459-471]: `def test_unexpected_adapter_error_is_one_failed_attempt(self)`
- **test `ConfiguredTests.test_cut_off_answer_is_resent_with_twice_the_room`** [L473-493]: `def test_cut_off_answer_is_resent_with_twice_the_room(self)`
- **method `ConfiguredTests.reasoning_context`** [L495-499]: `def reasoning_context(self, journal)`
- **test `ConfiguredTests.test_reasoning_gets_its_own_room_unless_the_answer_is_already_paid_for`** [L501-508]: `def test_reasoning_gets_its_own_room_unless_the_answer_is_already_paid_for(self)`
- **test `ConfiguredTests.test_a_small_budget_leaves_out_the_room_for_reasoning`** [L510-527]: `def test_a_small_budget_leaves_out_the_room_for_reasoning(self)`
- **test `ConfiguredTests.test_rerun_with_a_model_of_another_output_limit`** [L529-538]: `def test_rerun_with_a_model_of_another_output_limit(self)`
- **test `ConfiguredTests.test_findings_beside_a_source_doubt_are_kept`** [L540-553]: `def test_findings_beside_a_source_doubt_are_kept(self)`
- **test `ConfiguredTests.test_budget_exhaustion_stops_the_remaining_pages`** [L555-561]: `def test_budget_exhaustion_stops_the_remaining_pages(self)`
- **class `BudgetTests(unittest.TestCase)`** [L566-578]
- **test `BudgetTests.test_rerun_with_a_higher_budget_raises_the_ceiling`** [L567-578]: `def test_rerun_with_a_higher_budget_raises_the_ceiling(self)`
- **class `MirrorTests(unittest.TestCase)`** [L581-610]
- **test `MirrorTests.test_auto_mirrors_ltr_comics_into_rtl_languages_only`** [L582-588]: `def test_auto_mirrors_ltr_comics_into_rtl_languages_only(self)`
- **test `MirrorTests.test_mirror_region`** [L590-595]: `def test_mirror_region(self)`
- **test `MirrorTests.test_render_flips_art_and_keeps_sfx_readable`** [L597-610]: `def test_render_flips_art_and_keeps_sfx_readable(self)`
- **class `SeparateRegionsTests(unittest.TestCase)`** [L612-629]
- **method `SeparateRegionsTests.region`** [L613-614]: `def region(self, bbox, rows)`
- **test `SeparateRegionsTests.test_touching_balloons_do_not_share_space`** [L616-629]: `def test_touching_balloons_do_not_share_space(self)`
- **class `RecognizerAndPlacementTests(unittest.TestCase)`** [L635-663]
- **test `RecognizerAndPlacementTests.test_recognizer_role_in_configuration`** [L636-639]: `def test_recognizer_role_in_configuration(self)`
- **test `RecognizerAndPlacementTests.test_parse_placement`** [L641-649]: `def test_parse_placement(self)`
- **test `RecognizerAndPlacementTests.test_moved_region_takes_its_new_words`** [L652-663]: `def test_moved_region_takes_its_new_words(self)`
- **class `RecognizerFallbackTests(unittest.TestCase)`** [L666-691]
- **test `RecognizerFallbackTests.test_failing_recognizer_falls_back_to_the_translator`** [L667-691]: `def test_failing_recognizer_falls_back_to_the_translator(self)`
- **class `KeepOriginalTests(unittest.TestCase)`** [L694-718]
- **test `KeepOriginalTests.test_parse_footnote_only_for_scene_lettering`** [L695-701]: `def test_parse_footnote_only_for_scene_lettering(self)`
- **test `KeepOriginalTests.test_footnotes_in_the_bottom_margin`** [L703-713]: `def test_footnotes_in_the_bottom_margin(self)`
- **method `KeepOriginalTests.region`** [L715-718]: `def region(self, bbox)`
- **class `ComicPageTests(unittest.TestCase)`** [L721-730]
- **test `ComicPageTests.test_only_comic_pages_are_mirrored`** [L722-730]: `def test_only_comic_pages_are_mirrored(self)`

