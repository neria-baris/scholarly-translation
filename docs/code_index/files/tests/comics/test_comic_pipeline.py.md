# `tests/comics/test_comic_pipeline.py`

- Source: [tests/comics/test_comic_pipeline.py](../../../../../tests/comics/test_comic_pipeline.py)
- Kind: python
- Lines: 595

## Module docstring

> COMIC pipeline (audit/contracts/comic_translation.md): input loading, mock end-to-end,
> resume without resend, overflow shortening, failure isolation and automatic retry.
> Offline: detection/typesetting are stubs, models are fake adapters.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import pipeline` -> [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md) (line 18, via unique basename)
- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 19, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 20, via unique basename)
- `from scholarly_translation.budget.runtime_controls import ControlStore, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../../scholarly_translation/budget/runtime_controls.py.md) (line 422, via unique basename) (inside a function)
- `from scholarly_translation.comics import model` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 496, via unique basename) (inside a function)
- `from scholarly_translation.comics import model` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 536, via unique basename) (inside a function)
- `from scholarly_translation.core import target_languages` -> [scholarly_translation/core/target_languages.py](../../scholarly_translation/core/target_languages.py.md) (line 544, via unique basename) (inside a function)

### External (third-party)

- `PIL` (lines 15)
- `reportlab` (lines 16)
- `tests` (lines 21)

### Standard library

- `__future__` (lines 4)
- `contextlib` (lines 136, 156, 172, 181, 256)
- `io` (lines 6)
- `json` (lines 7)
- `pathlib` (lines 12)
- `re` (lines 8)
- `tempfile` (lines 9)
- `types` (lines 13)
- `unittest` (lines 10, 257)
- `zipfile` (lines 11)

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

- **function `png`** [L31-34]: `def png(image)`
- **function `stub_stages`** [L37-66]: `def stub_stages(limit=1000, calls=None)` - Two fixed candidates per page, a capacity/fit that overflows beyond ``limit`` characters.
- **class `FakeConfigured`** [L69-117] - A 'real' provider stand-in: metered completed results, valid JSON derived from the prompt.
- **method `FakeConfigured.__init__`** [L72-80]: `def __init__(self, bad_recognitions=0, transport_failures=0, translation_text=None, review=None, correction='תיקון מלא', reading=None)`
- **method `FakeConfigured.kind`** [L82-87]: `def kind(self, text)`
- **method `FakeConfigured.generate`** [L89-117]: `def generate(self, prompt, model)`
- **class `TempCase(unittest.TestCase)`** [L120-131]
- **method `TempCase.setUp`** [L121-124]: `def setUp(self)`
- **method `TempCase.write_pages`** [L126-131]: `def write_pages(self, folder, names=('1.png', '2.png'), scale=0.4)`
- **class `InputTests(TempCase)`** [L134-198]
- **method `InputTests.names`** [L135-138]: `def names(self, path, stack=None)`
- **test `InputTests.test_natural_sort_folder_ignores_other_files`** [L140-143]: `def test_natural_sort_folder_ignores_other_files(self)`
- **test `InputTests.test_single_image`** [L145-147]: `def test_single_image(self)`
- **test `InputTests.test_cbz_in_memory_with_traversal_and_junk_ignored`** [L149-163]: `def test_cbz_in_memory_with_traversal_and_junk_ignored(self)`
- **test `InputTests.test_pdf_pages_rendered`** [L165-178]: `def test_pdf_pages_rendered(self)`
- **test `InputTests.test_bad_inputs`** [L180-188]: `def test_bad_inputs(self)`
- **test `InputTests.test_pages_spec`** [L190-198]: `def test_pages_spec(self)`
- **class `MockEndToEndTests(TempCase)`** [L201-269]
- **test `MockEndToEndTests.test_outputs_and_valid_comic`** [L202-237]: `def test_outputs_and_valid_comic(self)`
- **test `MockEndToEndTests.test_pages_subset_keeps_numbering`** [L239-244]: `def test_pages_subset_keeps_numbering(self)`
- **test `MockEndToEndTests.test_notebook_read_at_start_and_written`** [L246-253]: `def test_notebook_read_at_start_and_written(self)`
- **test `MockEndToEndTests.test_cli_runs_and_prints_ascii`** [L255-264]: `def test_cli_runs_and_prints_ascii(self)`
- **test `MockEndToEndTests.test_configured_needs_a_config`** [L266-269]: `def test_configured_needs_a_config(self)`
- **class `ConfiguredTests(TempCase)`** [L272-415]
- **method `ConfiguredTests.setUp`** [L273-277]: `def setUp(self)`
- **method `ConfiguredTests.run_comic`** [L279-282]: `def run_comic(self, model, out='out', stages=None, **extra)`
- **method `ConfiguredTests.issue`** [L285-287]: `def issue(label, category='over_literal', severity='MINOR', span='', fix='תיקון', source_span='x')` decorators: @staticmethod
- **test `ConfiguredTests.test_span_found_is_replaced_without_a_call_then_rechecked`** [L289-299]: `def test_span_found_is_replaced_without_a_call_then_rechecked(self)`
- **test `ConfiguredTests.test_missing_span_goes_to_one_correction_call`** [L301-308]: `def test_missing_span_goes_to_one_correction_call(self)`
- **test `ConfiguredTests.test_review_suggestions_rule`** [L310-318]: `def test_review_suggestions_rule(self)`
- **test `ConfiguredTests.test_doubtful_source_is_reread_and_retranslated`** [L320-330]: `def test_doubtful_source_is_reread_and_retranslated(self)`
- **test `ConfiguredTests.test_review_unit_sizes`** [L332-339]: `def test_review_unit_sizes(self)`
- **test `ConfiguredTests.test_catalogue_specs_build_a_configuration`** [L341-348]: `def test_catalogue_specs_build_a_configuration(self)`
- **test `ConfiguredTests.test_rerun_makes_no_new_calls`** [L350-358]: `def test_rerun_makes_no_new_calls(self)`
- **test `ConfiguredTests.test_overflow_triggers_exactly_one_shorten_call`** [L360-369]: `def test_overflow_triggers_exactly_one_shorten_call(self)`
- **test `ConfiguredTests.test_overflow_that_remains_is_reported`** [L371-378]: `def test_overflow_that_remains_is_reported(self)`
- **test `ConfiguredTests.test_failing_validator_fails_one_page_only`** [L380-397]: `def test_failing_validator_fails_one_page_only(self)`
- **test `ConfiguredTests.test_cheap_failure_is_retried_automatically`** [L399-407]: `def test_cheap_failure_is_retried_automatically(self)`
- **test `ConfiguredTests.test_budget_exhaustion_stops_the_remaining_pages`** [L409-415]: `def test_budget_exhaustion_stops_the_remaining_pages(self)`
- **class `BudgetTests(unittest.TestCase)`** [L420-432]
- **test `BudgetTests.test_rerun_with_a_higher_budget_raises_the_ceiling`** [L421-432]: `def test_rerun_with_a_higher_budget_raises_the_ceiling(self)`
- **class `MirrorTests(unittest.TestCase)`** [L435-464]
- **test `MirrorTests.test_auto_mirrors_ltr_comics_into_rtl_languages_only`** [L436-442]: `def test_auto_mirrors_ltr_comics_into_rtl_languages_only(self)`
- **test `MirrorTests.test_mirror_region`** [L444-449]: `def test_mirror_region(self)`
- **test `MirrorTests.test_render_flips_art_and_keeps_sfx_readable`** [L451-464]: `def test_render_flips_art_and_keeps_sfx_readable(self)`
- **class `SeparateRegionsTests(unittest.TestCase)`** [L466-483]
- **method `SeparateRegionsTests.region`** [L467-468]: `def region(self, bbox, rows)`
- **test `SeparateRegionsTests.test_touching_balloons_do_not_share_space`** [L470-483]: `def test_touching_balloons_do_not_share_space(self)`
- **class `RecognizerAndPlacementTests(unittest.TestCase)`** [L489-503]
- **test `RecognizerAndPlacementTests.test_recognizer_role_in_configuration`** [L490-493]: `def test_recognizer_role_in_configuration(self)`
- **test `RecognizerAndPlacementTests.test_parse_placement`** [L495-503]: `def test_parse_placement(self)`
- **class `RecognizerFallbackTests(unittest.TestCase)`** [L506-531]
- **test `RecognizerFallbackTests.test_failing_recognizer_falls_back_to_the_translator`** [L507-531]: `def test_failing_recognizer_falls_back_to_the_translator(self)`
- **class `KeepOriginalTests(unittest.TestCase)`** [L534-583]
- **test `KeepOriginalTests.test_parse_footnote_only_for_scene_lettering`** [L535-541]: `def test_parse_footnote_only_for_scene_lettering(self)`
- **test `KeepOriginalTests.test_footnotes_in_the_bottom_margin`** [L543-553]: `def test_footnotes_in_the_bottom_margin(self)`
- **method `KeepOriginalTests.region`** [L555-558]: `def region(self, bbox)`
- **test `KeepOriginalTests.test_flat_kept_lettering_is_pasted_unmirrored`** [L560-568]: `def test_flat_kept_lettering_is_pasted_unmirrored(self)`
- **test `KeepOriginalTests.test_slanted_kept_lettering_goes_to_the_image_model`** [L570-583]: `def test_slanted_kept_lettering_goes_to_the_image_model(self)`
- **class `ComicPageTests(unittest.TestCase)`** [L586-595]
- **test `ComicPageTests.test_only_comic_pages_are_mirrored`** [L587-595]: `def test_only_comic_pages_are_mirrored(self)`

