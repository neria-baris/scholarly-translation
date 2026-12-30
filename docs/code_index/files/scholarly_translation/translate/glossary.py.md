# `scholarly_translation/translate/glossary.py`

- Source: [scholarly_translation/translate/glossary.py](../../../../../scholarly_translation/translate/glossary.py)
- Kind: python
- Lines: 300

## Module docstring

> Versioned scholarly terminology glossary.

## Imports

### Internal (repo files)

- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 11, via relative)
- `from ..core.source_reading import fingerprint, integer, nonempty, sha, strings, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 12, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 13, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `copy` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 375, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 376, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 621, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 753, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 918, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 975, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1045, import)
- [scholarly_translation/review/human_review.py](../review/human_review.py.md) (line 21, import)
- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 26, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 58, import)
- [scholarly_translation/translate/translation.py](translation.py.md) (line 23, import)
- [scholarly_translation/translate/translation_memory.py](translation_memory.py.md) (line 12, import)
- [scholarly_translation/ui/ui_decisions.py](../ui/ui_decisions.py.md) (line 5, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1437, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1443, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 12, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 13, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 353, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 371, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 392, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 411, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 445, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 492, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 526, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 17, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 20, import)
- [tests/models/test_timing.py](../../tests/models/test_timing.py.md) (line 12, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 10, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 14, import)
- [tests/review/test_review_suggestions.py](../../tests/review/test_review_suggestions.py.md) (line 12, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 13, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 19, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 22, import)
- [tests/translate/test_chapter_pipeline.py](../../tests/translate/test_chapter_pipeline.py.md) (line 16, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 19, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 21, import)
- [tests/translate/test_long_docs_integration.py](../../tests/translate/test_long_docs_integration.py.md) (line 14, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 20, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 15, import)
- [tests/translate/test_pipeline_recovery_contract.py](../../tests/translate/test_pipeline_recovery_contract.py.md) (line 14, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 12, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 16, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 13, import)
- [tests/ui/test_automation_2_contract.py](../../tests/ui/test_automation_2_contract.py.md) (line 9, import)
- [tests/ui/test_ui_decisions.py](../../tests/ui/test_ui_decisions.py.md) (line 12, import)

## Top-level constants

- `SCHEMA_VERSION`
- `STAGE`
- `_BINDING_FIELDS`
- `_RULE_FIELDS`

## Classes and functions

- **class `GlossaryError(ValueError)`** [L28-29] - Invalid glossary contract input; messages contain no supplied source text.
- **function `_require`** [L32-34]: `def _require(condition, message)`
- **function `new_store`** [L37-38]: `def new_store()`
- **function `_validate_scope`** [L41-46]: `def _validate_scope(scope)`
- **function `_validate_rule_row`** [L49-98]: `def _validate_rule_row(row)`
- **function `validate_glossary`** [L101-125]: `def validate_glossary(data)`
- **function `propose_rule`** [L128-174]: `def propose_rule(store, structure, unit_id, source_language, source_char_start, source_char_end, target_term, scope=None, loaded=False)`
- **function `review_rule`** [L177-210]: `def review_rule(store, rule_id, expected_version, expected_rule_fingerprint, actor, actor_kind, reason, status, target_term=None, scope=None)`
- **function `resolve_applicable`** [L213-264]: `def resolve_applicable(store, structure, unit_id)` - Return applicable approved/proposed rules for a real, validated unit.
- **function `effective_fingerprint`** [L267-271]: `def effective_fingerprint(rules)` - Only applied terminology meaning/scope; review metadata is not a dependency.
- **function `validate_resolution`** [L274-300]: `def validate_resolution(resolution, unit)`

