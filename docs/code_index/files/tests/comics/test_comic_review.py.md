# `tests/comics/test_comic_review.py`

- Source: [tests/comics/test_comic_review.py](../../../../../tests/comics/test_comic_review.py)
- Kind: python
- Lines: 107

## Module docstring

> COMIC review on the literary mechanism (audit/contracts/comic_review.md).

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import records, review` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md), [scholarly_translation/comics/review.py](../../scholarly_translation/comics/review.py.md) (line 8, via unique basename)
- `from scholarly_translation.comics.model import ComicModelError` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 9, via unique basename)
- `from scholarly_translation.comics import model, pipeline` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md), [scholarly_translation/comics/pipeline.py](../../scholarly_translation/comics/pipeline.py.md) (line 98, via unique basename) (inside a function)

### External (third-party)

- `PIL` (lines 6)

### Standard library

- `io` (lines 2)
- `json` (lines 3)
- `unittest` (lines 4)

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

- none

## Classes and functions

- **function `critique`** [L12-14]: `def critique(*issues, verdict=None)`
- **function `issue`** [L17-21]: `def issue(**fields)`
- **function `page`** [L24-32]: `def page(index, panels)`
- **class `CritiqueTests(unittest.TestCase)`** [L35-63]
- **test `CritiqueTests.test_pass_and_revise`** [L36-43]: `def test_pass_and_revise(self)`
- **test `CritiqueTests.test_rejects`** [L45-51]: `def test_rejects(self)`
- **test `CritiqueTests.test_review_suggestions_rule`** [L53-58]: `def test_review_suggestions_rule(self)`
- **test `CritiqueTests.test_apply_span_only_when_unique`** [L60-63]: `def test_apply_span_only_when_unique(self)`
- **class `UnitTests(unittest.TestCase)`** [L66-89]
- **test `UnitTests.test_scopes`** [L67-75]: `def test_scopes(self)`
- **test `UnitTests.test_unit_image_and_prompt`** [L77-89]: `def test_unit_image_and_prompt(self)`
- **class `GeometryGuardTests(unittest.TestCase)`** [L96-107]
- **test `GeometryGuardTests.test_far_mark_is_not_joined_and_two_texts_on_one_lettering_are`** [L97-107]: `def test_far_mark_is_not_joined_and_two_texts_on_one_lettering_are(self)`

