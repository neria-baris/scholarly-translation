# `scholarly_translation/review/output_checks.py`

- Source: [scholarly_translation/review/output_checks.py](../../../../../scholarly_translation/review/output_checks.py)
- Kind: python
- Lines: 169

## Module docstring

> Deterministic output checks (audit/contracts/target_languages.md).

## Imports

### Internal (repo files)

- `from ..core import target_languages, typography` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md), [scholarly_translation/core/typography.py](../core/typography.py.md) (line 14, via relative)
- `from ..translate.name_table import _nfc, _occurs, plain_form` -> [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 15, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `re` (lines 12)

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

- **function `_finding`** [L32-34]: `def _finding(kind, token=None, start=None, end=None, evidence=None)`
- **function `_plain`** [L37-40]: `def _plain(text)` - One spelling: no niqqud, one geresh, one gershayim, and a space for a hyphen or maqaf.
- **function `_sentences`** [L43-44]: `def _sentences(text)`
- **function `_length_ratio`** [L47-55]: `def _length_ratio(source, target, language, pack)`
- **function `_sentence_count`** [L58-62]: `def _sentence_count(source, target)`
- **function `_copied_run`** [L65-86]: `def _copied_run(source, target)`
- **function `_added_dash`** [L89-91]: `def _added_dash(source, target)`
- **function `_target_forms`** [L94-99]: `def _target_forms(form, pack)`
- **function `_contains`** [L102-115]: `def _contains(target, form, pack)` - ``form`` appears in ``target``; for Hebrew a prefix letter may stand before it.
- **function `_place`** [L118-120]: `def _place(form, source)`
- **function `_names`** [L123-131]: `def _names(source, target, entries, pack)`
- **function `_contains_term`** [L134-140]: `def _contains_term(target, form, pack)` - A term rendering appears in ``target``; for a prefixed script (Hebrew) hyphen, maqaf and
- **function `_terms`** [L143-153]: `def _terms(source, target, terms, pack)`
- **function `run_output_checks`** [L156-169]: `def run_output_checks(source_text, target_text, source_language, *, names=None, terms=None, pack=None)` - Deterministic findings for one translated unit (``[]`` for an empty target).

