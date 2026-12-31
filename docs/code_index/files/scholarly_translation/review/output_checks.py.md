# `scholarly_translation/review/output_checks.py`

- Source: [scholarly_translation/review/output_checks.py](../../../../../scholarly_translation/review/output_checks.py)
- Kind: python
- Lines: 183

## Module docstring

> Deterministic output checks (audit/contracts/target_languages.md).

## Imports

### Internal (repo files)

- `from ..core import target_languages, typography` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md), [scholarly_translation/core/typography.py](../core/typography.py.md) (line 15, via relative)
- `from ..translate.name_table import _nfc, _occurs, plain_form` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 16, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `math` (lines 12)
- `re` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 25, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 15, import)
- [tests/review/test_output_checks.py](../../tests/review/test_output_checks.py.md) (line 5, import)

## Top-level constants

- `COPY_CJK_CHARS`
- `COPY_WORDS`
- `MIN_RATIO_CHARS`
- `MIN_SENTENCES`
- `NAME_KINDS`
- `NOTE_ONLY_TYPES`
- `_CJK_RE`
- `_DASHES`
- `_MATH_RE`
- `_SENTENCE_END_RE`
- `_WORD_RE`

## Classes and functions

- **function `_finding`** [L36-38]: `def _finding(kind, token=None, start=None, end=None, evidence=None)`
- **function `_plain`** [L41-44]: `def _plain(text)` - One spelling: no niqqud, one geresh, one gershayim, and a space for a hyphen or maqaf.
- **function `_sentences`** [L47-48]: `def _sentences(text)`
- **function `_length_ratio`** [L51-60]: `def _length_ratio(source, target, language, pack)`
- **function `length_error`** [L63-69]: `def length_error(source, target, language)` - How far the length of a long unit's translation is from the expected one; 0 when it is within
- **function `_sentence_count`** [L72-76]: `def _sentence_count(source, target)`
- **function `_copied_run`** [L79-100]: `def _copied_run(source, target)`
- **function `_added_dash`** [L103-105]: `def _added_dash(source, target)`
- **function `_target_forms`** [L108-113]: `def _target_forms(form, pack)`
- **function `_contains`** [L116-129]: `def _contains(target, form, pack)` - ``form`` appears in ``target``; for Hebrew a prefix letter may stand before it.
- **function `_place`** [L132-134]: `def _place(form, source)`
- **function `_names`** [L137-145]: `def _names(source, target, entries, pack)`
- **function `_contains_term`** [L148-154]: `def _contains_term(target, form, pack)` - A term rendering appears in ``target``; for a prefixed script (Hebrew) hyphen, maqaf and
- **function `_terms`** [L157-167]: `def _terms(source, target, terms, pack)`
- **function `run_output_checks`** [L170-183]: `def run_output_checks(source_text, target_text, source_language, *, names=None, terms=None, pack=None)` - Deterministic findings for one translated unit (``[]`` for an empty target).

