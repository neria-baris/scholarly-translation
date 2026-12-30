# `scholarly_translation/review/output_checks.py`

- Source: [scholarly_translation/review/output_checks.py](../../../../../scholarly_translation/review/output_checks.py)
- Kind: python
- Lines: 165

## Module docstring

> Deterministic output checks (audit/contracts/target_languages.md).

## Imports

### Internal (repo files)

- `from ..core import target_languages, typography` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md), [scholarly_translation/core/typography.py](../core/typography.py.md) (line 15, via relative)
- `from ..translate.name_table import _occurs` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 16, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `re` (lines 12)
- `unicodedata` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 23, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 15, import)

## Top-level constants

- `COPY_CJK_CHARS`
- `COPY_WORDS`
- `MIN_RATIO_CHARS`
- `MIN_SENTENCES`
- `NAME_KINDS`
- `NOTE_ONLY_TYPES`
- `_CJK_RE`
- `_DASHES`
- `_JOINERS_RE`
- `_MATH_RE`
- `_NIQQUD_RE`
- `_SENTENCE_END_RE`
- `_WORD_RE`

## Classes and functions

- **function `_finding`** [L34-36]: `def _finding(kind, token=None, start=None, end=None, evidence=None)`
- **function `_plain`** [L39-41]: `def _plain(text)`
- **function `_sentences`** [L44-45]: `def _sentences(text)`
- **function `_length_ratio`** [L48-56]: `def _length_ratio(source, target, language, pack)`
- **function `_sentence_count`** [L59-63]: `def _sentence_count(source, target)`
- **function `_copied_run`** [L66-88]: `def _copied_run(source, target)`
- **function `_added_dash`** [L91-93]: `def _added_dash(source, target)`
- **function `_target_forms`** [L96-101]: `def _target_forms(form, pack)`
- **function `_contains`** [L104-113]: `def _contains(target, form, pack)` - ``form`` appears in ``target``; for Hebrew a prefix letter may stand before it.
- **function `_names`** [L116-125]: `def _names(source, target, entries, pack)`
- **function `_contains_term`** [L131-137]: `def _contains_term(target, form, pack)` - A term rendering appears in ``target``; for a prefixed script (Hebrew) hyphen, maqaf and
- **function `_terms`** [L140-149]: `def _terms(source, target, terms, pack)`
- **function `run_output_checks`** [L152-165]: `def run_output_checks(source_text, target_text, source_language, *, names=None, terms=None, pack=None)` - Deterministic findings for one translated unit (``[]`` for an empty target).

