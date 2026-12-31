# `tests/translate/test_meaning_review.py`

- Source: [tests/translate/test_meaning_review.py](../../../../../tests/translate/test_meaning_review.py)
- Kind: python
- Lines: 184

## Module docstring

> MEANING-REVIEW: a stronger model's first review, corrections by anchor without a model, and names
> corrected once for the whole book. Offline: mock adapters only.

## Imports

### Internal (repo files)

- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 9, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 13, via unique basename)

### External (third-party)

- `tests` (lines 15, 16, 17, 18)

### Standard library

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

- `NEW`
- `SETTINGS`

## Classes and functions

- **function `issue`** [L24-26]: `def issue(source, span, correction, number=1)`
- **class `MeaningReviewTests(unittest.TestCase)`** [L29-113]
- **method `MeaningReviewTests.setUpClass`** [L35-41]: `def setUpClass(cls)` decorators: @classmethod
- **method `MeaningReviewTests.adapters`** [L43-59]: `def adapters(self, reviews, kind='character')`
- **method `MeaningReviewTests.reviewed`** [L61-67]: `def reviewed(self, kind)`
- **test `MeaningReviewTests.test_remarks_are_corrected_in_place_and_a_persons_name_is_only_suggested`** [L69-79]: `def test_remarks_are_corrected_in_place_and_a_persons_name_is_only_suggested(self)`
- **test `MeaningReviewTests.test_a_title_is_corrected_once_in_the_whole_book`** [L81-92]: `def test_a_title_is_corrected_once_in_the_whole_book(self)`
- **test `MeaningReviewTests.test_a_book_without_the_choice_is_reviewed_as_before`** [L94-98]: `def test_a_book_without_the_choice_is_reviewed_as_before(self)`
- **test `MeaningReviewTests.test_the_choice_is_saved_and_priced`** [L100-113]: `def test_the_choice_is_saved_and_priced(self)`
- **class `AnchorTests(unittest.TestCase)`** [L116-180]
- **method `AnchorTests.corrected`** [L117-124]: `def corrected(self, text, *rows)`
- **test `AnchorTests.test_only_an_unambiguous_span_is_replaced`** [L126-138]: `def test_only_an_unambiguous_span_is_replaced(self)`
- **test `AnchorTests.test_the_quotation_marks_of_the_text_stay_and_are_no_reason_to_ask_a_model`** [L140-145]: `def test_the_quotation_marks_of_the_text_stay_and_are_no_reason_to_ask_a_model(self)`
- **test `AnchorTests.test_words_that_a_model_left_out_of_its_correction_are_put_back`** [L147-156]: `def test_words_that_a_model_left_out_of_its_correction_are_put_back(self)`
- **test `AnchorTests.test_quotation_marks_that_a_model_left_out_of_its_correction_are_put_back`** [L158-164]: `def test_quotation_marks_that_a_model_left_out_of_its_correction_are_put_back(self)`
- **test `AnchorTests.test_a_remark_on_a_bound_name_is_told_from_a_remark_on_a_sentence`** [L166-180]: `def test_a_remark_on_a_bound_name_is_told_from_a_remark_on_a_sentence(self)`

