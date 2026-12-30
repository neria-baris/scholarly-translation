# `scholarly_translation/learning/contracts.py`

- Source: [scholarly_translation/learning/contracts.py](../../../../../scholarly_translation/learning/contracts.py)
- Kind: python
- Lines: 349

## Module docstring

> LEARN schema 1: pure contracts shared by independent learning components.

## Imports

### Internal (repo files)

- `from .vocabulary import validate_vocabulary` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 184, via relative) (inside a function)
- `from .vocabulary import validate_vocabulary` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 223, via relative) (inside a function)
- `from .vocabulary import validate_vocabulary` -> [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 315, via relative) (inside a function)
- `from .dictionary import validate_entries` -> [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 322, via relative) (inside a function)
- `from .lesson import validate_lesson` -> [scholarly_translation/learning/lesson.py](lesson.py.md) (line 338, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `hashlib` (lines 4)
- `json` (lines 5)
- `math` (lines 6)
- `re` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/archive.py](archive.py.md) (line 19, import)
- [scholarly_translation/learning/assets.py](assets.py.md) (line 10, import)
- [scholarly_translation/learning/catalog.py](catalog.py.md) (line 8, import)
- [scholarly_translation/learning/controls.py](controls.py.md) (line 4, import)
- [scholarly_translation/learning/dictionary.py](dictionary.py.md) (line 13, import)
- [scholarly_translation/learning/epub_preserve.py](epub_preserve.py.md) (line 23, import)
- [scholarly_translation/learning/export.py](export.py.md) (line 13, import)
- [scholarly_translation/learning/frontmatter.py](frontmatter.py.md) (line 2, import)
- [scholarly_translation/learning/generation.py](generation.py.md) (line 15, import)
- [scholarly_translation/learning/importer.py](importer.py.md) (line 19, import)
- [scholarly_translation/learning/install_check.py](install_check.py.md) (line 8, import)
- [scholarly_translation/learning/lesson.py](lesson.py.md) (line 17, import)
- [scholarly_translation/learning/planner.py](planner.py.md) (line 9, import)
- [scholarly_translation/learning/render.py](render.py.md) (line 12, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 13, import)
- [scholarly_translation/learning/state.py](state.py.md) (line 10, import)
- [scholarly_translation/learning/store.py](store.py.md) (line 20, import)
- [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 5, import)
- [scholarly_translation/learning/vocabulary.py](vocabulary.py.md) (line 65, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 325, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 368, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 987, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1063, import)
- [tests/learning/fixtures.py](../../tests/learning/fixtures.py.md) (line 2, import)
- [tests/learning/test_learning_arabic.py](../../tests/learning/test_learning_arabic.py.md) (line 4, import)
- [tests/learning/test_learning_archive.py](../../tests/learning/test_learning_archive.py.md) (line 12, import)
- [tests/learning/test_learning_assets.py](../../tests/learning/test_learning_assets.py.md) (line 8, import)
- [tests/learning/test_learning_catalog_v2.py](../../tests/learning/test_learning_catalog_v2.py.md) (line 7, import)
- [tests/learning/test_learning_contracts.py](../../tests/learning/test_learning_contracts.py.md) (line 4, import)
- [tests/learning/test_learning_controls.py](../../tests/learning/test_learning_controls.py.md) (line 9, import)
- [tests/learning/test_learning_cumulative.py](../../tests/learning/test_learning_cumulative.py.md) (line 11, import)
- [tests/learning/test_learning_dictionary.py](../../tests/learning/test_learning_dictionary.py.md) (line 7, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 9, import)
- [tests/learning/test_learning_export.py](../../tests/learning/test_learning_export.py.md) (line 8, import)
- [tests/learning/test_learning_export_service.py](../../tests/learning/test_learning_export_service.py.md) (line 10, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 6, import)
- [tests/learning/test_learning_generation.py](../../tests/learning/test_learning_generation.py.md) (line 5, import)
- [tests/learning/test_learning_generation.py](../../tests/learning/test_learning_generation.py.md) (line 101, import)
- [tests/learning/test_learning_import.py](../../tests/learning/test_learning_import.py.md) (line 12, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 8, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 266, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 10, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 169, import)
- [tests/learning/test_learning_multilingual.py](../../tests/learning/test_learning_multilingual.py.md) (line 9, import)
- [tests/learning/test_learning_open_vocabulary.py](../../tests/learning/test_learning_open_vocabulary.py.md) (line 7, import)
- [tests/learning/test_learning_parallel.py](../../tests/learning/test_learning_parallel.py.md) (line 12, import)
- [tests/learning/test_learning_planner.py](../../tests/learning/test_learning_planner.py.md) (line 7, import)
- [tests/learning/test_learning_planner.py](../../tests/learning/test_learning_planner.py.md) (line 17, import)
- [tests/learning/test_learning_planner.py](../../tests/learning/test_learning_planner.py.md) (line 46, import)
- [tests/learning/test_learning_render.py](../../tests/learning/test_learning_render.py.md) (line 4, import)
- [tests/learning/test_learning_salvage.py](../../tests/learning/test_learning_salvage.py.md) (line 6, import)
- [tests/learning/test_learning_state.py](../../tests/learning/test_learning_state.py.md) (line 5, import)
- [tests/learning/test_learning_store.py](../../tests/learning/test_learning_store.py.md) (line 7, import)
- [tests/learning/test_learning_store.py](../../tests/learning/test_learning_store.py.md) (line 66, import)

## Top-level constants

- `DEFAULT_LEVELS`
- `MAX_CHUNK_CHARS`
- `POLICY_VERSION`
- `SCHEMA_VERSION`
- `SUPPORTED_LANGUAGE_CODES`

## Classes and functions

- **class `LearningError(ValueError)`** [L23-26]
- **method `LearningError.__init__`** [L24-26]: `def __init__(self, code, message=None)`
- **function `unwrap_json_fence`** [L29-33]: `def unwrap_json_fence(raw)` - A reply that is exactly one fenced JSON block (common for models without
- **function `require`** [L36-38]: `def require(condition, code='invalid_record', message=None)`
- **function `fingerprint`** [L41-43]: `def fingerprint(value)`
- **function `text_hash`** [L46-47]: `def text_hash(text)`
- **function `check_id`** [L50-53]: `def check_id(value)`
- **function `require_fields`** [L56-58]: `def require_fields(row, fields, optional=(), code='invalid_record')`
- **function `_version`** [L61-62]: `def _version(row)`
- **function `_integer`** [L65-66]: `def _integer(value, minimum=0)`
- **function `_text`** [L69-70]: `def _text(value, limit=2000000, empty=False)`
- **function `_ids`** [L73-76]: `def _ids(rows, key)`
- **function `source_hash`** [L79-80]: `def source_hash(source)`
- **function `validate_source`** [L83-111]: `def validate_source(source)`
- **function `validate_catalog`** [L114-166]: `def validate_catalog(catalog)`
- **function `new_learner`** [L169-174]: `def new_learner(language='fr', learner_id='local', catalog_version=None)`
- **function `validate_learner`** [L177-209]: `def validate_learner(learner)`
- **function `validate_session`** [L212-242]: `def validate_session(session)`
- **function `session_is_active`** [L245-252]: `def session_is_active(learner, session)` - Explicit membership for parallel records, revision guard for legacy ones.
- **function `validate_plan`** [L255-295]: `def validate_plan(plan)`
- **function `validate_generated`** [L298-327]: `def validate_generated(chunk)`
- **function `validate_recap`** [L330-340]: `def validate_recap(recap)`
- **function `word_count`** [L343-345]: `def word_count(text)` - Whitespace-delimited tokens containing a letter; combining marks preserved.
- **function `prepared_hash`** [L348-349]: `def prepared_hash(chunks, recaps)`

