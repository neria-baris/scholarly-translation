# `scholarly_translation/core/document_state.py`

- Source: [scholarly_translation/core/document_state.py](../../../../../scholarly_translation/core/document_state.py)
- Kind: python
- Lines: 257

## Module docstring

> Session D extension: small, versioned, source-backed persistent document
> state carried across chapters.

## Imports

### Internal (repo files)

- `from .source_reading import fingerprint, integer, nonempty, strings` -> [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 25, via relative)
- `from .store import deterministic_id` -> [scholarly_translation/core/store.py](store.py.md) (line 26, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 20)
- `copy` (lines 22)
- `json` (lines 23)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 37, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 13, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 46, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 20, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 8, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 16, import)
- [tests/translate/test_lit_notebook_integration.py](../../tests/translate/test_lit_notebook_integration.py.md) (line 205, import)

## Top-level constants

- `ACTOR_KINDS`
- `CATEGORIES`
- `CERTAINTY_LEVELS`
- `MAX_ITEMS`
- `MAX_LABEL_CHARS`
- `MAX_REASON_CHARS`
- `MAX_VALUE_CHARS`
- `SCHEMA_VERSION`
- `STAGE`
- `_ITEM_FIELDS`
- `_SOURCE_REF_FIELDS`

## Classes and functions

- **class `DocumentStateError(ValueError)`** [L50-51] - Invalid persistent document state input; never includes full source/chapter text.
- **function `_require`** [L54-56]: `def _require(condition, message)`
- **function `new_document_state`** [L59-62]: `def new_document_state(document_id)`
- **function `validate_source_ref`** [L65-75]: `def validate_source_ref(ref, *, document_id=None)`
- **function `_validate_item_row`** [L78-100]: `def _validate_item_row(row, document_id)`
- **function `validate_document_state`** [L103-125]: `def validate_document_state(state)`
- **function `_latest_by_key`** [L128-136]: `def _latest_by_key(state)` - Most recent version of every (category, label) item key.
- **function `propose_item`** [L139-153]: `def propose_item(*, category, label, value, certainty, source, reason)` - Build one candidate persistent-state update (not yet committed).
- **function `find_conflicts`** [L156-172]: `def find_conflicts(state, candidates)` - Deterministic contradiction detection against the current latest
- **function `commit_update`** [L175-224]: `def commit_update(state, candidates, *, chapter_node_id, actor, actor_kind, reason, acknowledged_contradictions=())` - Append accepted candidate items as one new persistent-state revision.
- **function `effective_fingerprint`** [L227-236]: `def effective_fingerprint(state)` - Fingerprint of only the current latest view (what actually gets
- **function `render_persistent_state_text`** [L239-257]: `def render_persistent_state_text(state)` - Bounded, labelled rendering of the current latest state for the

