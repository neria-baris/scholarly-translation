# `scholarly_translation/review/human_review.py`

- Source: [scholarly_translation/review/human_review.py](../../../../../scholarly_translation/review/human_review.py)
- Kind: python
- Lines: 479

## Module docstring

> Gate 9: local human review, explicit decision and bilingual export.

## Imports

### Internal (repo files)

- `from ..core.formal_checks import run_formal_checks` -> [scholarly_translation/core/formal_checks.py](../core/formal_checks.py.md) (line 20, via relative)
- `from ..translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 21, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 22, via relative)
- `from .semantic_review import BYPASS_TRIGGER_TYPES, CRITIC_TRIGGER_TYPES, SemanticReviewRequestError, build_semantic_review_request, detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](semantic_review.py.md) (line 23, via relative)
- `from ..core.source_reading import StructureError, fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 30, via relative)
- `from ..translate.translation import TranslationRequestError, build_translation_request` -> [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 31, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 11)
- `dataclasses` (lines 16)
- `datetime` (lines 17)
- `html` (lines 13)
- `json` (lines 14)
- `re` (lines 15)
- `typing` (lines 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 919, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 976, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1046, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 354, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 11, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 181, import)

## Top-level constants

- `ACTIONS`
- `CANDIDATE_ORIGINS`
- `DECISION_FIELDS`
- `PROTECTED_FORMAL_TYPES`
- `REVIEW_REQUIRED_TRIGGER_TYPES`
- `SCHEMA_VERSION`
- `STAGE`
- `_HEBREW_RE`

## Classes and functions

- **class `HumanReviewRequestError(ValueError)`** [L57-58] - Invalid, stale or tampered human-review input; never includes source/draft text.
- **function `_require`** [L61-63]: `def _require(condition, message)`
- **class `ReviewUnit`** [L67-79] decorators: @dataclass(frozen=True) - Resolved, source/policy-bound reviewable unit. Not a decision or an approval.
- **function `resolve_review_unit`** [L82-161]: `def resolve_review_unit(structure, glossary, draft, review=None) -> ReviewUnit` - Bind a Gate-7 draft and optional Gate-8 review to their canonical source/policy identity.
- **function `_evidence_link`** [L164-168]: `def _evidence_link(review_unit: ReviewUnit) -> str`
- **function `decision_template`** [L171-187]: `def decision_template(review_unit: ReviewUnit) -> dict` - A filled-in-identity, action-blank decision skeleton. Never itself an approval.
- **function `render_review_page`** [L190-308]: `def render_review_page(review_unit: ReviewUnit) -> str` - Static, escaped local HTML: source/evidence, Hebrew draft, flags, glossary, history.
- **function `_validate_candidate`** [L311-321]: `def _validate_candidate(review_unit: ReviewUnit, decision: dict) -> None`
- **function `_validate_prior`** [L324-337]: `def _validate_prior(review_unit: ReviewUnit, decision: dict, previous: Optional[dict]) -> None`
- **function `run_human_review`** [L340-420]: `def run_human_review(review_unit: ReviewUnit, decision: dict, previous: Optional[dict] = None) -> dict` - Validate an explicit human decision and produce a schema-1 `human-review@1` record.
- **function `latest_decision`** [L423-438]: `def latest_decision(records) -> Optional[dict]` - Return the one record in a history not superseded by another, or None.
- **function `export_bilingual_html`** [L441-479]: `def export_bilingual_html(review_unit: ReviewUnit, record: dict) -> str` - Escaped bilingual HTML for a *currently valid* approved human-review record only.

