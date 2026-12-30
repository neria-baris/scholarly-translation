# `scholarly_translation/review/semantic_review.py`

- Source: [scholarly_translation/review/semantic_review.py](../../../../../scholarly_translation/review/semantic_review.py)
- Kind: python
- Lines: 186

## Module docstring

> Deterministic risk flags over a source unit.

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `re` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 27, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 11, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 3, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 8, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 27, import)

## Top-level constants

- `ACADEMIC_PHRASES`
- `ACADEMIC_TRIGGER_TYPES`
- `MAX_ACADEMIC_TRIGGERS_PER_TYPE`
- `MAX_LITERARY_TRIGGERS_PER_TYPE`
- `MODALITY_WORDS`
- `NEGATION_WORDS`
- `OCR_WARNING_TYPES`
- `QUANTIFIER_WORDS`
- `_ACADEMIC_PATTERNS`
- `_CONTRACTED_NOT_RE`
- `_DASH_DIALOGUE_RE`
- `_EXCLAIM_RE`
- `_ITALIC_RE`
- `_QUOTE_RES`

## Classes and functions

- **function `_word_hits`** [L90-95]: `def _word_hits(words, text)`
- **function `_trigger`** [L98-99]: `def _trigger(trigger_type, start, end, token)`
- **function `_academic_triggers`** [L102-118]: `def _academic_triggers(text, source_language)`
- **function `_literary_triggers`** [L121-143]: `def _literary_triggers(text, source_language)`
- **function `detect_risk_triggers`** [L146-186]: `def detect_risk_triggers(unit, source_language, draft_findings, reading_origin=None, profile=None, academic=False)` - Deterministic flags only; never a semantic-error assertion by itself.

