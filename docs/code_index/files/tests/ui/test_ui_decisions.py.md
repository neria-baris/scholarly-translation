# `tests/ui/test_ui_decisions.py`

- Source: [tests/ui/test_ui_decisions.py](../../../../../tests/ui/test_ui_decisions.py)
- Kind: python
- Lines: 137

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate.glossary import new_store, propose_rule, review_rule` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 12, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 14, via unique basename)
- `from scholarly_translation.ui.ui_decisions import UIDecisionError, glossary_action, glossary_options, source_decisions, source_options` -> [scholarly_translation/ui/ui_decisions.py](../../scholarly_translation/ui/ui_decisions.py.md) (line 15, via unique basename)
- `from scholarly_translation.ui.web_ui import ROOT, make_handler` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 18, via unique basename)

### External (third-party)

- `reportlab` (lines 9, 10)

### Standard library

- `http` (lines 5)
- `json` (lines 1)
- `pathlib` (lines 6)
- `tempfile` (lines 2)
- `threading` (lines 3)
- `unittest` (lines 4)
- `urllib` (lines 7)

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

- **class `LocalDecisionFormsTests(unittest.TestCase)`** [L21-133]
- **method `LocalDecisionFormsTests.setUp`** [L22-33]: `def setUp(self)`
- **method `LocalDecisionFormsTests.tearDown`** [L35-36]: `def tearDown(self)`
- **method `LocalDecisionFormsTests._source_request`** [L38-42]: `def _source_request(self)`
- **test `LocalDecisionFormsTests.test_explicit_source_choice_creates_resolved_units`** [L44-50]: `def test_explicit_source_choice_creates_resolved_units(self)`
- **test `LocalDecisionFormsTests.test_stale_or_anonymous_source_choice_is_rejected`** [L52-60]: `def test_stale_or_anonymous_source_choice_is_rejected(self)`
- **test `LocalDecisionFormsTests.test_term_proposal_and_human_review_use_exact_binding`** [L62-84]: `def test_term_proposal_and_human_review_use_exact_binding(self)`
- **test `LocalDecisionFormsTests.test_browser_endpoints_create_new_source_and_glossary_artifacts`** [L86-133]: `def test_browser_endpoints_create_new_source_and_glossary_artifacts(self)`

