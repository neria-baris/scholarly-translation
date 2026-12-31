# `tests/translate/test_chapter_pipeline.py`

- Source: [tests/translate/test_chapter_pipeline.py](../../../../../tests/translate/test_chapter_pipeline.py)
- Kind: python
- Lines: 324

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 10, via unique basename)
- `from scholarly_translation.translate.chapter_pipeline import ChapterPipelineError, build_batch_translation_prompt, estimate_output_token_cap, parse_batch_translation_response, plan_chapter` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.document_draft import extract_structure` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 15, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 16, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 17, via unique basename)

### External (third-party)

- `reportlab` (lines 7, 8)

### Standard library

- `json` (lines 1)
- `pathlib` (lines 5)
- `tempfile` (lines 2)
- `textwrap` (lines 3)
- `unittest` (lines 4)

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

- `HEBREW`

## Classes and functions

- **function `_build_pdf`** [L22-42]: `def _build_pdf(path, pages_lines)`
- **function `_config`** [L45-64]: `def _config(usable_context_tokens=6000, roles=('translator',))`
- **class `ChapterPipelineTests(unittest.TestCase)`** [L67-320]
- **method `ChapterPipelineTests.setUp`** [L68-71]: `def setUp(self)`
- **method `ChapterPipelineTests._structure`** [L73-76]: `def _structure(self, pages_lines)`
- **test `ChapterPipelineTests.test_parse_batch_translation_response_happy_path`** [L80-85]: `def test_parse_batch_translation_response_happy_path(self)`
- **test `ChapterPipelineTests.test_rejects_unknown_unit_id`** [L87-90]: `def test_rejects_unknown_unit_id(self)`
- **test `ChapterPipelineTests.test_drops_extra_item_for_a_context_unit`** [L92-104]: `def test_drops_extra_item_for_a_context_unit(self)`
- **test `ChapterPipelineTests.test_rejects_duplicate_unit_id`** [L106-109]: `def test_rejects_duplicate_unit_id(self)`
- **test `ChapterPipelineTests.test_rejects_missing_unit_id`** [L111-114]: `def test_rejects_missing_unit_id(self)`
- **test `ChapterPipelineTests.test_rejects_out_of_order`** [L116-119]: `def test_rejects_out_of_order(self)`
- **test `ChapterPipelineTests.test_rejects_non_hebrew_target`** [L121-124]: `def test_rejects_non_hebrew_target(self)`
- **test `ChapterPipelineTests.test_rejects_empty_translation`** [L126-129]: `def test_rejects_empty_translation(self)`
- **test `ChapterPipelineTests.test_rejects_truncated_json`** [L131-134]: `def test_rejects_truncated_json(self)`
- **test `ChapterPipelineTests.test_tolerates_closers_fence_and_leading_text_but_not_trailing_text`** [L136-143]: `def test_tolerates_closers_fence_and_leading_text_but_not_trailing_text(self)`
- **test `ChapterPipelineTests.test_a_bare_quotation_mark_inside_a_hebrew_word_is_text`** [L145-153]: `def test_a_bare_quotation_mark_inside_a_hebrew_word_is_text(self)`
- **test `ChapterPipelineTests.test_text_before_the_answer_is_skipped_and_counted`** [L155-171]: `def test_text_before_the_answer_is_skipped_and_counted(self)`
- **test `ChapterPipelineTests.test_approved_echo_and_empty_note_are_repaired`** [L173-184]: `def test_approved_echo_and_empty_note_are_repaired(self)`
- **test `ChapterPipelineTests.test_punctuation_slips_around_complete_items_are_tolerated`** [L186-199]: `def test_punctuation_slips_around_complete_items_are_tolerated(self)`
- **test `ChapterPipelineTests.test_content_still_decides_and_truncation_still_fails`** [L201-215]: `def test_content_still_decides_and_truncation_still_fails(self)`
- **test `ChapterPipelineTests.test_never_falls_back_to_source_text`** [L217-221]: `def test_never_falls_back_to_source_text(self)`
- **test `ChapterPipelineTests.test_accepts_untranslatable_unit_kept_verbatim`** [L223-230]: `def test_accepts_untranslatable_unit_kept_verbatim(self)`
- **test `ChapterPipelineTests.test_untranslatable_exemption_requires_source_and_no_words`** [L232-245]: `def test_untranslatable_exemption_requires_source_and_no_words(self)`
- **test `ChapterPipelineTests.test_output_token_cap_is_deterministic_and_monotonic`** [L249-253]: `def test_output_token_cap_is_deterministic_and_monotonic(self)`
- **test `ChapterPipelineTests.test_plan_whole_chapter_when_it_fits`** [L257-265]: `def test_plan_whole_chapter_when_it_fits(self)`
- **test `ChapterPipelineTests.test_plan_splits_when_translator_capacity_is_small`** [L267-285]: `def test_plan_splits_when_translator_capacity_is_small(self)`
- **test `ChapterPipelineTests.test_checked_quality_requires_chapter_qa_and_semantic_reviewer`** [L287-292]: `def test_checked_quality_requires_chapter_qa_and_semantic_reviewer(self)`
- **test `ChapterPipelineTests.test_checked_quality_plans_with_required_roles_configured`** [L294-302]: `def test_checked_quality_plans_with_required_roles_configured(self)`
- **test `ChapterPipelineTests.test_too_large_single_unit_is_explicit_error_never_cropped`** [L304-310]: `def test_too_large_single_unit_is_explicit_error_never_cropped(self)`
- **test `ChapterPipelineTests.test_batch_prompt_has_stable_prefix_and_dynamic_suffix`** [L314-320]: `def test_batch_prompt_has_stable_prefix_and_dynamic_suffix(self)`

