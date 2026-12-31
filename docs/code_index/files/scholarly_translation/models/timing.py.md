# `scholarly_translation/models/timing.py`

- Source: [scholarly_translation/models/timing.py](../../../../../scholarly_translation/models/timing.py)
- Kind: python
- Lines: 45

## Module docstring

> Wall-time planning estimate for provider calls: a hypothesis, not a provider promise.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 37, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 57, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 1195, import)
- [tests/models/test_timing.py](../../tests/models/test_timing.py.md) (line 10, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 14, import)

## Top-level constants

- `DEFAULT_PROFILE`
- `OUTPUT_SHARE`
- `OVERLAP_MIN_CHAPTERS`
- `OVERLAP_TIME_SHARE`
- `PARALLEL_TIME_SHARE`
- `PROFILES`
- `TIMING_VERSION`

## Classes and functions

- **function `call_seconds`** [L33-38]: `def call_seconds(provider_type, model, input_tokens, output_tokens)` - Expected wall seconds of one provider call; a mock call takes none.
- **function `planned_seconds`** [L41-45]: `def planned_seconds(provider_type, model, input_tokens, output_cap)` - Low/expected/high wall seconds of a planned first pass, its share of

