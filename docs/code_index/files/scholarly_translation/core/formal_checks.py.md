# `scholarly_translation/core/formal_checks.py`

- Source: [scholarly_translation/core/formal_checks.py](../../../../../scholarly_translation/core/formal_checks.py)
- Kind: python
- Lines: 159

## Module docstring

> Gate 7: pure, deterministic formal checks over a source unit and its draft.

## Imports

### Internal (repo files)

- `from . import target_languages` -> [scholarly_translation/core/target_languages.py](target_languages.py.md) (line 13, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 7)
- `collections` (lines 11)
- `re` (lines 9)
- `unicodedata` (lines 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/core/article_layout.py](article_layout.py.md) (line 399, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 26, import)
- [scholarly_translation/review/human_review.py](../review/human_review.py.md) (line 20, import)
- [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 24, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 22, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 52, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 22, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 10, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 19, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 10, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 12, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 26, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 15, import)

## Top-level constants

- `_CITATION_RE`
- `_DOMAIN_RE`
- `_EMAIL_RE`
- `_FOOTNOTE_RE`
- `_FORMULA_RE`
- `_HEBREW_RE`
- `_MATH_CHARS`
- `_MATH_FUNCTIONS`
- `_NUMBER_RE`
- `_PROPER_NAME_RE`
- `_ROMAN_RE`
- `_ROMAN_WORDS`
- `_SENTENCE_WORDS`
- `_TOKEN_EDGE`
- `_URL_RE`

## Classes and functions

- **function `_is_math_token`** [L48-57]: `def _is_math_token(token)` - Variables, operators, Greek letters, super/subscripts and function names.
- **function `has_translatable_words`** [L60-80]: `def has_translatable_words(text)` - True when ``text`` contains a word a translator should render in Hebrew.
- **class `FormalCheckError(ValueError)`** [L83-84] - Invalid input to the formal checker.
- **function `_normalize`** [L87-88]: `def _normalize(text)`
- **function `_spans`** [L91-92]: `def _spans(pattern, text)`
- **function `_missing_findings`** [L95-111]: `def _missing_findings(pattern, finding_type, source_text, target_text)`
- **function `run_formal_checks`** [L114-159]: `def run_formal_checks(source_text, target_text, source_language)` - Typed findings over protected source elements.

