# `tests/review/test_cross_chapter_qa.py`

- Source: [tests/review/test_cross_chapter_qa.py](../../../../../tests/review/test_cross_chapter_qa.py)
- Kind: python
- Lines: 195

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../../scholarly_translation/review/cross_chapter_qa.py.md) (line 4, via unique basename)

### External (third-party)

- none

### Standard library

- `types` (lines 2)
- `unittest` (lines 1)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `HEB`
- `SRC`

## Classes and functions

- **function `issue_block`** [L10-11]: `def issue_block(cat='consistency', sev='MAJOR', span='שיי', corr='שֵׁאי', n=1)`
- **function `reply`** [L14-15]: `def reply(issues, verdict='REVISE', notes='ok')`
- **class `WindowTests(unittest.TestCase)`** [L18-30]
- **test `WindowTests.test_table`** [L19-27]: `def test_table(self)`
- **test `WindowTests.test_key`** [L29-30]: `def test_key(self)`
- **class `PromptTests(unittest.TestCase)`** [L33-51]
- **test `PromptTests.test_headers_and_none`** [L37-46]: `def test_headers_and_none(self)`
- **test `PromptTests.test_names_given`** [L48-51]: `def test_names_given(self)`
- **class `ParseTests(unittest.TestCase)`** [L54-96]
- **method `ParseTests.parse`** [L55-56]: `def parse(self, raw)`
- **test `ParseTests.test_positive`** [L58-64]: `def test_positive(self)`
- **test `ParseTests.test_pass_none`** [L66-68]: `def test_pass_none(self)`
- **test `ParseTests.test_quoted_span_grounded`** [L70-72]: `def test_quoted_span_grounded(self)`
- **test `ParseTests.test_drop_rules`** [L74-82]: `def test_drop_rules(self)`
- **test `ParseTests.test_needs_human`** [L84-96]: `def test_needs_human(self)`
- **function `rec`** [L99-100]: `def rec(uid, src='', tgt='')`
- **class `LocateTests(unittest.TestCase)`** [L103-150]
- **method `LocateTests.issue`** [L104-105]: `def issue(self, span, cat='consistency')`
- **test `LocateTests.test_single`** [L107-109]: `def test_single(self)`
- **test `LocateTests.test_multi_short_consistency`** [L111-113]: `def test_multi_short_consistency(self)`
- **test `LocateTests.test_short_span_matches_whole_words_only`** [L115-123]: `def test_short_span_matches_whole_words_only(self)`
- **test `LocateTests.test_quoted_word_fragment_is_still_located`** [L125-127]: `def test_quoted_word_fragment_is_still_located(self)`
- **test `LocateTests.test_too_many`** [L129-131]: `def test_too_many(self)`
- **test `LocateTests.test_long_span_ambiguous`** [L133-136]: `def test_long_span_ambiguous(self)`
- **test `LocateTests.test_continuity_multi_ambiguous`** [L138-140]: `def test_continuity_multi_ambiguous(self)`
- **test `LocateTests.test_source_only`** [L142-146]: `def test_source_only(self)`
- **test `LocateTests.test_not_found`** [L148-150]: `def test_not_found(self)`
- **class `CapTests(unittest.TestCase)`** [L153-161]
- **method `CapTests.sel`** [L154-155]: `def sel(self, v)`
- **test `CapTests.test_cap`** [L157-161]: `def test_cap(self)`
- **class `NiqqudFilterTests(unittest.TestCase)`** [L164-191] - EXPORT-NIQQUD: a correction that only adds niqqud is not an inconsistency.
- **method `NiqqudFilterTests.parse`** [L169-170]: `def parse(self, raw)`
- **test `NiqqudFilterTests.test_adding_niqqud_dropped`** [L172-178]: `def test_adding_niqqud_dropped(self)`
- **test `NiqqudFilterTests.test_only_niqqud_issue_needs_no_revision`** [L180-183]: `def test_only_niqqud_issue_needs_no_revision(self)`
- **test `NiqqudFilterTests.test_removing_niqqud_kept`** [L185-187]: `def test_removing_niqqud_kept(self)`
- **test `NiqqudFilterTests.test_prompt_says_prose_is_unvocalized`** [L189-191]: `def test_prompt_says_prose_is_unvocalized(self)`

