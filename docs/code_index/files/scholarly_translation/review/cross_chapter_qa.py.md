# `scholarly_translation/review/cross_chapter_qa.py`

- Source: [scholarly_translation/review/cross_chapter_qa.py](../../../../../scholarly_translation/review/cross_chapter_qa.py)
- Kind: python
- Lines: 202

## Module docstring

> Cross-chapter QA: windows of consecutive chapters, prompt, response parsing, unit location.

## Imports

### Internal (repo files)

- `from ..translate.name_table import plain_form` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 8, via relative)
- `from ..budget.reasoning_budget import review_output_cap` -> [scholarly_translation/budget/reasoning_budget.py](../budget/reasoning_budget.py.md) (line 9, via relative)
- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 10, via relative)
- `from .review_qa import SEVERITIES, VERDICTS, _CHAPTER_ISSUE_RE, _changes_nothing, _issue_slices, _malformed_issues, _unwrap, ground_span` -> [scholarly_translation/review/review_qa.py](review_qa.py.md) (line 11, via relative)

### External (third-party)

- none

### Standard library

- `pathlib` (lines 6)
- `re` (lines 5)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 22, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 11, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 12, import)
- [tests/review/test_cross_chapter_qa.py](../../tests/review/test_cross_chapter_qa.py.md) (line 4, import)
- [tests/translate/test_scholarly_math.py](../../tests/translate/test_scholarly_math.py.md) (line 17, import)

## Top-level constants

- `CROSS_ISSUE_CATEGORIES`
- `MAX_OUTPUT_TOKENS`
- `SHORT_SPAN_CHARS`
- `WINDOW_CHAPTERS`
- `_OUTPUT_CONTRACT`
- `_PREFIX_LETTERS`
- `_PROFILE_CHECKS`
- `_PROMPT_PATH`

## Classes and functions

- **function `windows`** [L62-73]: `def windows(n)` - 0-based inclusive (start, end) windows of WINDOW_CHAPTERS chapters, one chapter of overlap.
- **function `window_key`** [L76-77]: `def window_key(window)`
- **function `build_cross_qa_prompt`** [L80-108]: `def build_cross_qa_prompt(chapters, names_text, notebook_text, profile, reference_index=None)` - ``reference_index``: the overlap chapter (0-based) already checked with the chapters
- **function `_needs_human`** [L111-113]: `def _needs_human(error, verdict=None, notes='', dropped=0)`
- **function `_adds_niqqud_only`** [L116-120]: `def _adds_niqqud_only(span, correction)` - True when the correction is the span with niqqud added (removing niqqud is a real fix).
- **function `parse_cross_qa_response`** [L123-163]: `def parse_cross_qa_response(raw, source_text, hebrew_text)`
- **function `_whole_word_re`** [L169-173]: `def _whole_word_re(span)` - ``span`` as a whole word, after up to three Hebrew prefix letters.
- **function `locate_issue_units`** [L176-198]: `def locate_issue_units(issue, records, max_units=80)` - (records, reason): reason in ok | ambiguous | not_found | too_many.
- **function `cross_qa_output_cap`** [L201-202]: `def cross_qa_output_cap(selection)`

