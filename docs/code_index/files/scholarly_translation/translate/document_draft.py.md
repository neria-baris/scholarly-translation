# `scholarly_translation/translate/document_draft.py`

- Source: [scholarly_translation/translate/document_draft.py](../../../../../scholarly_translation/translate/document_draft.py)
- Kind: python
- Lines: 1255

## Module docstring

> Automated whole-document drafts, driven by the canonical translation
> backend (Session F/G). No source or scholarly approval is inferred beyond
> the single, explicitly-logged auto-accept decision described below.

## Imports

### Internal (repo files)

- `from . import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 37, via relative)
- `from . import job_blocks` -> [scholarly_translation/translate/job_blocks.py](job_blocks.py.md) (line 38, via relative)
- `from . import term_correction` -> [scholarly_translation/translate/term_correction.py](term_correction.py.md) (line 39, via relative)
- `from ..review import review_salvage` -> [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 40, via relative)
- `from ..sources import scanned_ocr` -> [scholarly_translation/sources/scanned_ocr.py](../sources/scanned_ocr.py.md) (line 41, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 42, via relative)
- `from . import user_glossary` -> [scholarly_translation/translate/user_glossary.py](user_glossary.py.md) (line 43, via relative)
- `from . import context_strategy` -> [scholarly_translation/translate/context_strategy.py](context_strategy.py.md) (line 44, via relative)
- `from ..core import document_structure` -> [scholarly_translation/core/document_structure.py](../core/document_structure.py.md) (line 45, via relative)
- `from ..sources import epub_extract` -> [scholarly_translation/sources/epub_extract.py](../sources/epub_extract.py.md) (line 46, via relative)
- `from ..sources import pdf_extract` -> [scholarly_translation/sources/pdf_extract.py](../sources/pdf_extract.py.md) (line 47, via relative)
- `from ..core import segmentation` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 48, via relative)
- `from ..core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 49, via relative)
- `from ..core.source_reading import text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 50, via relative)
- `from ..export.common import ExportError` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 51, via relative)
- `from ..core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 52, via relative)
- `from ..export.epub import export_epub_from_document_structure` -> [scholarly_translation/export/epub.py](../export/epub.py.md) (line 53, via relative)
- `from ..export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 54, via relative)
- `from .glossary import new_store` -> [scholarly_translation/translate/glossary.py](glossary.py.md) (line 55, via relative)
- `from ..models import catalog` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 56, via relative)
- `from ..models import timing` -> [scholarly_translation/models/timing.py](../models/timing.py.md) (line 57, via relative)
- `from ..models.adapter import OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 58, via relative)
- `from ..models.config import ModelConfigError, ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 59, via relative)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 60, via relative)
- `from .translation import TranslationBudgetError, TranslationRequestError, build_translation_request, run_translation` -> [scholarly_translation/translate/translation.py](translation.py.md) (line 61, via relative)
- `from .translation_profiles import SUPPORTED_PROFILE_IDS` -> [scholarly_translation/translate/translation_profiles.py](translation_profiles.py.md) (line 67, via relative)
- `from ..export.common import list_pdf_fonts` -> [scholarly_translation/export/common.py](../export/common.py.md) (line 329, via relative) (inside a function)
- `from ..export.html import export_html` -> [scholarly_translation/export/html.py](../export/html.py.md) (line 474, via relative) (inside a function)
- `from ..models.catalog import estimate_cost` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 1194, via relative) (inside a function)
- `from ..models.timing import planned_seconds` -> [scholarly_translation/models/timing.py](../models/timing.py.md) (line 1195, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 22)
- `dataclasses` (lines 33)
- `datetime` (lines 34)
- `filecmp` (lines 24)
- `json` (lines 25)
- `math` (lines 26)
- `os` (lines 27)
- `pathlib` (lines 35)
- `re` (lines 28)
- `secrets` (lines 29)
- `shutil` (lines 30)
- `threading` (lines 31)
- `time` (lines 32)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/importer.py](../learning/importer.py.md) (line 17, import)
- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 2666, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 223, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 519, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 13, import)
- [tests/export/test_library_html.py](../../tests/export/test_library_html.py.md) (line 20, import)
- [tests/review/test_cross_review_action.py](../../tests/review/test_cross_review_action.py.md) (line 12, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 22, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 19, import)
- [tests/sources/test_long_docs_input.py](../../tests/sources/test_long_docs_input.py.md) (line 13, import)
- [tests/sources/test_pdf_extract.py](../../tests/sources/test_pdf_extract.py.md) (line 101, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 22, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 18, import)
- [tests/translate/test_chapter_pipeline.py](../../tests/translate/test_chapter_pipeline.py.md) (line 15, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 13, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 16, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 81, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 422, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 9, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 18, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 14, import)
- [tests/translate/test_meaning_review.py](../../tests/translate/test_meaning_review.py.md) (line 12, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 13, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 17, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 13, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 16, import)
- [tests/ui/test_automation_2_contract.py](../../tests/ui/test_automation_2_contract.py.md) (line 8, import)
- [tests/ui/test_job_blocks_http.py](../../tests/ui/test_job_blocks_http.py.md) (line 121, import)

## Top-level constants

- `BUDGET_REQUIRED_MESSAGE`
- `LANGUAGES`
- `MAX_FILE_BYTES`
- `MAX_PAGES`
- `MAX_SOURCE_CHARS`
- `MIN_CHAPTER_CHARS`
- `MODEL_CHOICES`
- `QUALITY_MODES`
- `_CJK_RE`
- `_EPUB_ERROR_MESSAGES`
- `_JAPANESE_CHAPTER_RE`
- `_LANGUAGE_WORD_RE`
- `_QUALITY_POLICIES`

## Classes and functions

- **class `DocumentDraftError(ValueError)`** [L89-90]
- **function `_detect_language`** [L97-105]: `def _detect_language(document) -> str`
- **function `_auto_accept_decisions`** [L108-139]: `def _auto_accept_decisions(document, unit_policy=None, ocr_bundle=None)` - Resolve each page's sole usable (digital) candidate automatically.
- **function `source_kind_for`** [L142-148]: `def source_kind_for(path)`
- **function `chapter_groups`** [L160-183]: `def chapter_groups(structure, units)` - Pure partition of ``units`` (document order) into contiguous groups.
- **function `_chapter_label`** [L186-195]: `def _chapter_label(node)` - What names a chapter: its number when it has one, so a running header ("Chapter 1 The War",
- **function `_join_bare_headings`** [L198-212]: `def _join_bare_headings(structure, groups)` - A group without any text of its own (a contents line, a part title) joins the next group.
- **function `_is_epub_structure`** [L215-221]: `def _is_epub_structure(structure)`
- **function `_spine_groups`** [L224-242]: `def _spine_groups(units)`
- **function `_planned_structure`** [L245-254]: `def _planned_structure(path, language, configuration, document=None, ocr_bundle=None)` - Structure for a planned run: default units unless an actual unit is too
- **function `extract_document`** [L257-285]: `def extract_document(path, language='auto')` - Validated schema-3 extraction with the source language resolved (no OCR yet).
- **function `structure_from_document`** [L288-301]: `def structure_from_document(document, unit_policy=None, ocr_bundle=None)` - Canonical structure from an extracted document (and its OCR bundle, if any).
- **function `extract_structure`** [L304-312]: `def extract_structure(path, language='auto', unit_policy=None, ocr_bundle=None)` - Extract a PDF or EPUB into the canonical schema-2 document_structure,
- **function `validate_settings`** [L315-386]: `def validate_settings(settings)`
- **function `_with_meaning_reviewer`** [L389-400]: `def _with_meaning_reviewer(configuration)` - The model configuration with the stronger first reviewer (MEANING-REVIEW), at the native OpenAI provider.
- **function `_check_source_differs`** [L403-406]: `def _check_source_differs(document, settings)` - A detected source language equal to the target language cannot be translated.
- **function `_write_json`** [L409-423]: `def _write_json(path, value)`
- **function `_build_translations_mapping`** [L426-430]: `def _build_translations_mapping(units)`
- **function `_partial_translations_mapping`** [L433-438]: `def _partial_translations_mapping(job)` - Translated units plus every not-yet-translated unit in its source text.
- **function `render_download`** [L441-444]: `def render_download(job, kind, source_path=None, font_id=None, partial=False)` - Rebuild the translated document in the job's target language (see ``_render_download``).
- **function `_render_download`** [L447-493]: `def _render_download(job, kind, source_path=None, font_id=None, partial=False)` - Rebuild the translated document from the job's current (possibly
- **class `DocumentJobs`** [L496-1255] - One active document worker; durable local results. A document started or continued meanwhile
- **method `DocumentJobs.__init__`** [L501-510]: `def __init__(self, root, adapter_factory=None, user_glossary_path=None)`
- **method `DocumentJobs._folder`** [L512-515]: `def _folder(self, job_id)`
- **method `DocumentJobs.get`** [L517-540]: `def get(self, job_id)`
- **method `DocumentJobs._persist`** [L542-544]: `def _persist(self, job)`
- **method `DocumentJobs.queue_position`** [L546-549]: `def queue_position(self, job_id)` - ``(place in line or None, how many documents wait)``.
- **method `DocumentJobs._launch`** [L551-560]: `def _launch(self, job)` - Run ``job`` now, or put it in line (the lock is held). A stopped document that is about to
- **method `DocumentJobs._begin`** [L562-566]: `def _begin(self, job)`
- **method `DocumentJobs._start_next`** [L568-577]: `def _start_next(self)`
- **method `DocumentJobs.start`** [L579-623]: `def start(self, path, settings, paid_confirm=False, adapter_factory=None)`
- **method `DocumentJobs.source_path`** [L625-630]: `def source_path(self, job_id, source_kind)` - The persisted original upload for a completed EPUB job's export,
- **method `DocumentJobs._translation_adapter`** [L632-635]: `def _translation_adapter(self, request)`
- **method `DocumentJobs._target_settings`** [L637-641]: `def _target_settings(self, job_id)`
- **method `DocumentJobs._run`** [L643-645]: `def _run(self, job, path)`
- **method `DocumentJobs._read_document`** [L647-659]: `def _read_document(self, job, path)`
- **method `DocumentJobs._run_body`** [L661-735]: `def _run_body(self, job, path)` - A new job from its file, or a resumed one from its saved structure: finished journal steps
- **method `DocumentJobs._read_scanned_pages`** [L737-775]: `def _read_scanned_pages(self, job, path, document)` - OCR stage for scanned PDF pages (None when every page has digital text):
- **method `DocumentJobs._vision_review`** [L777-805]: `def _vision_review(self, job, bundle, document, progress)`
- **method `DocumentJobs._run_auto_mode`** [L807-839]: `def _run_auto_mode(self, job, structure, glossary, units)` - Auto/mock mode: no configured provider, so no real cost and no
- **method `DocumentJobs.blocker`** [L841-852]: `def blocker(self, job_id, job=None)` - Why this automation job cannot continue and the user's choices, or None.
- **method `DocumentJobs.decide`** [L854-875]: `def decide(self, job_id, option_id, value=None)` - Apply the user's explicit choice for the current block. Sends nothing;
- **method `DocumentJobs.recheck_saved_reviews`** [L877-881]: `def recheck_saved_reviews(self, job_id)` - Re-read saved review/QA answers with the current parser (no provider call)
- **method `DocumentJobs._recheck_saved_reviews`** [L883-900]: `def _recheck_saved_reviews(self, job_id)`
- **method `DocumentJobs.cross_chapter_review`** [L902-926]: `def cross_chapter_review(self, job_id)` - Prepare a cross-chapter review (name table + windows of chapters) for an existing
- **method `DocumentJobs.apply_review_suggestions`** [L928-947]: `def apply_review_suggestions(self, job_id)` - Reopen the finished chapters whose review suggestions were never applied. Sends
- **method `DocumentJobs.correct_term`** [L949-978]: `def correct_term(self, job_id, source, target, expected_revision=None)` - Correct one name or term inside this book. Without ``expected_revision`` only shows what
- **method `DocumentJobs.delete`** [L980-996]: `def delete(self, job_id)` - Permanently remove a saved job folder (source copy, translation, journal,
- **method `DocumentJobs._delete_uploaded_copies`** [L998-1003]: `def _delete_uploaded_copies(self, folder)` - The browser's upload of the same file is a second copy of the source.
- **method `DocumentJobs.pause`** [L1005-1028]: `def pause(self, job_id)` - Request a safe pause of a running automation job: the in-flight
- **method `DocumentJobs.resume`** [L1030-1069]: `def resume(self, job_id, path=None, adapter_factory=None)` - Resume a paused (or interrupted) automation job from its saved
- **method `DocumentJobs.auto_retry_pending`** [L1071-1073]: `def auto_retry_pending(self, job_id)` - The stopped job is about to resume by itself (or that is being decided right now).
- **method `DocumentJobs._auto_continue`** [L1075-1080]: `def _auto_continue(self, job)`
- **method `DocumentJobs._schedule_auto_retry`** [L1082-1116]: `def _schedule_auto_retry(self, job)` - Apply the user's standing rule (job_blocks.auto_decision) to a job that
- **method `DocumentJobs._auto_resume`** [L1118-1134]: `def _auto_resume(self, job_id, token)` - Resume after the automatic wait, unless the user acted meanwhile (resumed,
- **method `DocumentJobs.preview`** [L1136-1142]: `def preview(self, path, settings)` - Thin cost/plan preview for a prospective automation run: no job
- **method `DocumentJobs._preview`** [L1144-1188]: `def _preview(self, path, settings)`
- **method `DocumentJobs._scanned_preview`** [L1190-1223]: `def _scanned_preview(self, document, settings, configuration)` - Preview for a PDF with scanned pages: the text does not exist before OCR,
- **method `DocumentJobs.review`** [L1225-1227]: `def review(self, job_id, unit_index, target_text, expected_revision)`
- **method `DocumentJobs._review_locked`** [L1229-1231]: `def _review_locked(self, job_id, unit_index, target_text, expected_revision)`
- **method `DocumentJobs._review_locked_body`** [L1233-1255]: `def _review_locked_body(self, job_id, unit_index, target_text, expected_revision)`

