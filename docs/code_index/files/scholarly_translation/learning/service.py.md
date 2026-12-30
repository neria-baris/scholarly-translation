# `scholarly_translation/learning/service.py`

- Source: [scholarly_translation/learning/service.py](../../../../../scholarly_translation/learning/service.py)
- Kind: python
- Lines: 950

## Module docstring

> Isolated learning orchestration; the translation worker is never invoked.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, POLICY_VERSION, SUPPORTED_LANGUAGE_CODES, check_id, require, validate_source, word_count, session_is_active` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 13, via relative)
- `from .catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](catalog.py.md) (line 15, via relative)
- `from .vocabulary import effective_catalog, merge_vocabulary` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 16, via relative)
- `from .controls import DEFAULT_LEARNING_MODEL, auto_context_chars, learning_model_options, validate_options, surrounding_context` -> [scholarly_translation/learning/controls.py](controls.py.md) (line 17, via relative)
- `from .archive import save_personal_archive` -> [scholarly_translation/learning/archive.py](archive.py.md) (line 19, via relative)
- `from .importer import import_hebrew_epub, import_translation_job` -> [scholarly_translation/learning/importer.py](importer.py.md) (line 20, via relative)
- `from .planner import plan_book, replan_chunk` -> [scholarly_translation/learning/planner.py](planner.py.md) (line 21, via relative)
- `from .generation import book_notebook, build_request, new_foreign_words, parse_response, build_chapter_recap` -> [scholarly_translation/learning/generation.py](generation.py.md) (line 22, via relative)
- `from .lesson import LESSON_OUTPUT_TOKENS, LESSON_STAGE, build_lesson_request, parse_lesson, unavailable_lesson` -> [scholarly_translation/learning/lesson.py](lesson.py.md) (line 24, via relative)
- `from .dictionary import dictionary_view` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 26, via relative)
- `from .render import render_chunk` -> [scholarly_translation/learning/render.py](render.py.md) (line 27, via relative)
- `from .store import LearningStore` -> [scholarly_translation/learning/store.py](store.py.md) (line 28, via relative)
- `from ..budget.reasoning_budget import review_reasoning_headroom` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 53, via relative) (inside a function)
- `from ..models.settings import build_configuration` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 94, via relative) (inside a function)
- `from .assets import retain_epub` -> [scholarly_translation/learning/assets.py](assets.py.md) (line 145, via relative) (inside a function)
- `from ..budget.runtime_controls import ControlStore, RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 392, via relative) (inside a function)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 466, via relative) (inside a function)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 509, via relative) (inside a function)
- `from ..translate.chapter_pipeline import _controlled` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 539, via relative) (inside a function)
- `from ..budget.runtime_controls import ControlStore` -> [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 540, via relative) (inside a function)
- `from ..core.work_journal import WorkJournal` -> [scholarly_translation/core/work_journal.py](../core/work_journal.py.md) (line 541, via relative) (inside a function)
- `from .frontmatter import passthrough` -> [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 574, via relative) (inside a function)
- `from ..models.adapter import PRICING_VERSION` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 631, via relative) (inside a function)
- `from ..models.adapter import OpenAIConfigurationError, ProviderRefusedError` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 690, via relative) (inside a function)
- `from ..translate.job_blocks import AUTO_ACCEPT_BELOW_USD, AUTO_ACCEPT_MAX_STREAK, AUTO_RETRY_DELAYS` -> [scholarly_translation/translate/job_blocks.py](../translate/job_blocks.py.md) (line 751, via relative) (inside a function)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 761, via relative) (inside a function)
- `from ..translate.chapter_pipeline import _controlled` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 795, via relative) (inside a function)
- `from ..models.adapter import PRICING_VERSION` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 796, via relative) (inside a function)
- `from .export import export_learning_book` -> [scholarly_translation/learning/export.py](export.py.md) (line 907, via relative) (inside a function)
- `from .assets import load_epub` -> [scholarly_translation/learning/assets.py](assets.py.md) (line 925, via relative) (inside a function)
- `from .epub_preserve import build_preserved_epub` -> [scholarly_translation/learning/epub_preserve.py](epub_preserve.py.md) (line 930, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `copy` (lines 4)
- `json` (lines 5)
- `os` (lines 6)
- `pathlib` (lines 7)
- `secrets` (lines 8)
- `shutil` (lines 9)
- `threading` (lines 10)
- `time` (lines 11)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 259, import)
- [tests/learning/test_learning_assets.py](../../tests/learning/test_learning_assets.py.md) (line 9, import)
- [tests/learning/test_learning_assets.py](../../tests/learning/test_learning_assets.py.md) (line 68, import)
- [tests/learning/test_learning_controls.py](../../tests/learning/test_learning_controls.py.md) (line 10, import)
- [tests/learning/test_learning_cumulative.py](../../tests/learning/test_learning_cumulative.py.md) (line 18, import)
- [tests/learning/test_learning_dictionary.py](../../tests/learning/test_learning_dictionary.py.md) (line 10, import)
- [tests/learning/test_learning_export_service.py](../../tests/learning/test_learning_export_service.py.md) (line 11, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 7, import)
- [tests/learning/test_learning_http.py](../../tests/learning/test_learning_http.py.md) (line 12, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 9, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 12, import)
- [tests/learning/test_learning_multilingual.py](../../tests/learning/test_learning_multilingual.py.md) (line 10, import)
- [tests/learning/test_learning_parallel.py](../../tests/learning/test_learning_parallel.py.md) (line 13, import)
- [tests/learning/test_learning_salvage.py](../../tests/learning/test_learning_salvage.py.md) (line 263, import)

## Top-level constants

- `INVALID_ANSWER_RETRY_DELAYS`
- `_NOT_RETRIABLE`

## Classes and functions

- **class `LearningService`** [L39-950]
- **method `LearningService._dense_output_cap`** [L41-47]: `def _dense_output_cap(plan, configuration)` decorators: @staticmethod
- **method `LearningService._with_reasoning`** [L50-61]: `def _with_reasoning(tokens, configuration)` decorators: @staticmethod - Add the selected reasoning level's headroom (reasoning tokens count
- **method `LearningService._shared_cap`** [L63-68]: `def _shared_cap(self, job, configuration)`
- **method `LearningService._chapter_ids`** [L71-72]: `def _chapter_ids(job)` decorators: @staticmethod
- **method `LearningService._max_calls`** [L74-76]: `def _max_calls(self, job)`
- **method `LearningService.__init__`** [L78-121]: `def __init__(self, root)`
- **method `LearningService._save`** [L123-139]: `def _save(self)`
- **method `LearningService._add_source`** [L141-151]: `def _add_source(self, source, *, epub=None, asset_kind='original')`
- **method `LearningService.import_epub`** [L153-155]: `def import_epub(self, content, title=None)`
- **method `LearningService.import_translation`** [L157-159]: `def import_translation(self, snapshot, *, epub_template=None)`
- **method `LearningService._title`** [L161-164]: `def _title(self, source)` - The learner-facing name: a rename lives in the book index, never in
- **method `LearningService._chapters`** [L166-172]: `def _chapters(self, book_id)` - Chapter ids and titles. Sources are immutable: read once, then kept in the book index.
- **method `LearningService.rename_book`** [L174-183]: `def rename_book(self, book_id, title)`
- **method `LearningService.delete_book`** [L185-203]: `def delete_book(self, book_id)` - Remove a book from the list. A book under active learning is
- **method `LearningService.summary`** [L205-237]: `def summary(self)`
- **method `LearningService._model_of`** [L240-242]: `def _model_of(job)` decorators: @staticmethod
- **method `LearningService._auto_retry_view`** [L245-251]: `def _auto_retry_view(job)` decorators: @staticmethod
- **method `LearningService._archive_snapshot`** [L253-263]: `def _archive_snapshot(self, learner, *, progress=None, chapter=None)`
- **method `LearningService.select_language`** [L265-271]: `def select_language(self, language)`
- **method `LearningService._progress`** [L273-323]: `def _progress(self, learner, sessions)`
- **method `LearningService._dictionary_sources`** [L325-341]: `def _dictionary_sources(self, learner, sessions)`
- **method `LearningService._known_entry_ids`** [L343-353]: `def _known_entry_ids(self, sid, language)`
- **method `LearningService.grammar_notebook`** [L355-374]: `def grammar_notebook(self)` - Every received chapter lesson of the selected language, by book; no model call.
- **method `LearningService._upgrade_inactive_learner`** [L376-389]: `def _upgrade_inactive_learner(self, learner, catalog)`
- **method `LearningService._ledger_statuses`** [L391-406]: `def _ledger_statuses(self, sid)`
- **method `LearningService._usage`** [L408-417]: `def _usage(self, sid)`
- **method `LearningService._page_language`** [L419-423]: `def _page_language(self, shown)` - The selected language; refuses a page that still shows another one (it was changed in another window).
- **method `LearningService.set_effort`** [L425-436]: `def set_effort(self, level_id, language=None)`
- **method `LearningService.start`** [L438-462]: `def start(self, book_id, budget_usd, configuration, adapter_factory, *, background=True, context_chars=None, output_tokens=None, skip_initial_chapters=0, language=None)`
- **method `LearningService.resume`** [L464-505]: `def resume(self, session_id, adapter_factory, *, background=True, budget_usd=None, context_chars=None, output_tokens=None, retry=False, _automatic=False)`
- **method `LearningService.job_configuration`** [L507-513]: `def job_configuration(self, session_id)` - The model configuration a saved preparation was started with.
- **method `LearningService.pause`** [L515-527]: `def pause(self, session_id)`
- **method `LearningService.abandon`** [L529-536]: `def abandon(self, session_id)`
- **method `LearningService._run`** [L538-716]: `def _run(self, sid, configuration, adapter_factory)`
- **method `LearningService._schedule`** [L719-722]: `def _schedule(delay, function, args)` decorators: @staticmethod
- **method `LearningService._spent`** [L724-729]: `def _spent(self, sid)` - Charges so far, uncertain holds included (worst case).
- **method `LearningService._new_words_used`** [L732-737]: `def _new_words_used(job)` decorators: @staticmethod - New foreign words spent so far in this book: persisted per job; for older
- **method `LearningService._accepted`** [L739-743]: `def _accepted(self, sid)` - A validated answer ends any failure row; later waste counts from here.
- **method `LearningService._plan_auto_retry`** [L745-771]: `def _plan_auto_retry(self, sid)` - User rule (shared with translation, job_blocks): a failed, truncated,
- **method `LearningService._auto_resume`** [L773-791]: `def _auto_resume(self, sid, token, adapter_factory)` - Resend unless the user acted meanwhile (resumed, paused or abandoned).
- **method `LearningService._prepare_lessons`** [L793-851]: `def _prepare_lessons(self, sid, configuration, adapter_factory, controls, journal, prior)` - One grammar-lesson call per chapter after all chunks; False when paused.
- **method `LearningService._finish_status`** [L853-858]: `def _finish_status(self, sid, status)`
- **method `LearningService.reader`** [L860-891]: `def reader(self, session_id, chapter_index=0, *, gloss_on_click=False)`
- **method `LearningService.cursor`** [L893-903]: `def cursor(self, session_id, chapter_index)`
- **method `LearningService.export_book`** [L905-941]: `def export_book(self, session_id, *, format='epub', include_meanings=True, preserve_layout=True)` - Download the complete frozen learning edition without reading/progress effects.
- **method `LearningService.complete`** [L943-950]: `def complete(self, session_id, expected_prepared_hash, completion_id)`

