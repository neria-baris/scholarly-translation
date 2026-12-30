# `scholarly_translation/__main__.py`

- Source: [scholarly_translation/__main__.py](../../../../scholarly_translation/__main__.py)
- Kind: python
- Lines: 1350

## Module docstring

> Offline CLI: demo persists a synthetic document, inspect prints it back.

## Imports

### Internal (repo files)

- `from .models.provider import ConfigValidationError, ProviderConfig, UnsupportedProviderError, build_adapter` -> [scholarly_translation/models/provider.py](models/provider.py.md) (line 12, via relative)
- `from .core.records import Document, Page, RecordValidationError, Segment` -> [scholarly_translation/core/records.py](core/records.py.md) (line 13, via relative)
- `from .core.store import deterministic_id, load_document, save_document` -> [scholarly_translation/core/store.py](core/store.py.md) (line 14, via relative)
- `from .budget.usage import UsageEvent, append_usage` -> [scholarly_translation/budget/usage.py](budget/usage.py.md) (line 15, via relative)
- `from .sources.pdf_extract import ExtractionError, extract_pdf, render_pages, write_comparison_html` -> [scholarly_translation/sources/pdf_extract.py](sources/pdf_extract.py.md) (line 173, via relative) (inside a function)
- `from .sources.ocr import OCRInputError, run_ocr` -> [scholarly_translation/sources/ocr.py](sources/ocr.py.md) (line 212, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 255, via relative) (inside a function)
- `from .core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 283, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 284, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 335, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 336, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, new_store` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 375, via relative) (inside a function)
- `from .translate.glossary import propose_rule, resolve_applicable, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 376, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 377, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 378, via relative) (inside a function)
- `from .translate.translation_memory import MemoryError, new_store` -> [scholarly_translation/translate/translation_memory.py](translate/translation_memory.py.md) (line 379, via relative) (inside a function)
- `from .translate.translation_memory import remember, validate_memory` -> [scholarly_translation/translate/translation_memory.py](translate/translation_memory.py.md) (line 380, via relative) (inside a function)
- `from .models.adapter import DiagnosticRequest, OpenAIConfigurationError, RequestValidationError, SYNTHETIC_MARKER, build_adapter` -> [scholarly_translation/models/adapter.py](models/adapter.py.md) (line 509, via relative) (inside a function)
- `from .models.adapter import OPENAI_MAX_OUTPUT_TOKENS, PRICING_VERSION` -> [scholarly_translation/models/adapter.py](models/adapter.py.md) (line 594, via relative) (inside a function)
- `from .budget.runtime_controls import ControlStore, PersistentBudget, RuntimeCache, RuntimeControlsError, validate_store_path, DEFAULT_CONTROL_STORE` -> [scholarly_translation/budget/runtime_controls.py](budget/runtime_controls.py.md) (line 595, via relative) (inside a function)
- `from .budget.runtime_controls import _identifier` -> [scholarly_translation/budget/runtime_controls.py](budget/runtime_controls.py.md) (line 600, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 621, via relative) (inside a function)
- `from .models.adapter import OpenAIConfigurationError, RequestValidationError` -> [scholarly_translation/models/adapter.py](models/adapter.py.md) (line 622, via relative) (inside a function)
- `from .budget.runtime_controls import RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](budget/runtime_controls.py.md) (line 623, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 624, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 625, via relative) (inside a function)
- `from .translate.translation import TranslationRequestError, build_translation_request, build_translation_request_for_role, run_translation` -> [scholarly_translation/translate/translation.py](translate/translation.py.md) (line 626, via relative) (inside a function)
- `from .models.config import ModelConfigError, load_model_configuration` -> [scholarly_translation/models/config.py](models/config.py.md) (line 630, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 753, via relative) (inside a function)
- `from .models.adapter import OpenAIConfigurationError` -> [scholarly_translation/models/adapter.py](models/adapter.py.md) (line 754, via relative) (inside a function)
- `from .budget.runtime_controls import RuntimeControlsError` -> [scholarly_translation/budget/runtime_controls.py](budget/runtime_controls.py.md) (line 755, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 756, via relative) (inside a function)
- `from .review.semantic_review import SEMANTIC_REVIEW_MODELS, SemanticReviewRequestError, build_semantic_review_request, build_semantic_review_request_for_role, run_semantic_review` -> [scholarly_translation/review/semantic_review.py](review/semantic_review.py.md) (line 757, via relative) (inside a function)
- `from .models.config import ModelConfigError, load_model_configuration` -> [scholarly_translation/models/config.py](models/config.py.md) (line 762, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 763, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 918, via relative) (inside a function)
- `from .review.human_review import HumanReviewRequestError, render_review_page, resolve_review_unit` -> [scholarly_translation/review/human_review.py](review/human_review.py.md) (line 919, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 920, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 921, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 975, via relative) (inside a function)
- `from .review.human_review import HumanReviewRequestError, resolve_review_unit, run_human_review` -> [scholarly_translation/review/human_review.py](review/human_review.py.md) (line 976, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 977, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 978, via relative) (inside a function)
- `from .core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 1016, via relative) (inside a function)
- `from .translate.glossary import GlossaryError, validate_glossary` -> [scholarly_translation/translate/glossary.py](translate/glossary.py.md) (line 1045, via relative) (inside a function)
- `from .review.human_review import HumanReviewRequestError, export_bilingual_html, latest_decision, resolve_review_unit` -> [scholarly_translation/review/human_review.py](review/human_review.py.md) (line 1046, via relative) (inside a function)
- `from .core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](core/segmentation.py.md) (line 1047, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 1048, via relative) (inside a function)
- `from .review.evaluation import EvaluationError, build_report` -> [scholarly_translation/review/evaluation.py](review/evaluation.py.md) (line 1109, via relative) (inside a function)
- `from .core.source_reading import StructureError` -> [scholarly_translation/core/source_reading.py](core/source_reading.py.md) (line 1110, via relative) (inside a function)
- `from .budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path` -> [scholarly_translation/budget/runtime_controls.py](budget/runtime_controls.py.md) (line 1149, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 2)
- `argparse` (lines 4)
- `hashlib` (lines 6)
- `json` (lines 5)
- `pathlib` (lines 10)
- `sys` (lines 7)
- `time` (lines 8)
- `urllib` (lines 306, 307, 461, 462, 675, 676, 812, 813, 897, 898)
- `uuid` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/budget/test_runtime_controls.py](../tests/budget/test_runtime_controls.py.md) (line 769, import)
- [tests/budget/test_runtime_controls.py](../tests/budget/test_runtime_controls.py.md) (line 786, import)
- [tests/budget/test_runtime_controls.py](../tests/budget/test_runtime_controls.py.md) (line 794, import)
- [tests/core/test_data_spine.py](../tests/core/test_data_spine.py.md) (line 10, import)
- [tests/core/test_skeleton.py](../tests/core/test_skeleton.py.md) (line 12, import)
- [tests/core/test_structure.py](../tests/core/test_structure.py.md) (line 12, import)
- [tests/models/test_model_adapter.py](../tests/models/test_model_adapter.py.md) (line 9, import)
- [tests/review/test_evaluation.py](../tests/review/test_evaluation.py.md) (line 6, import)
- [tests/review/test_human_review.py](../tests/review/test_human_review.py.md) (line 419, import)
- [tests/review/test_semantic_review.py](../tests/review/test_semantic_review.py.md) (line 11, import)
- [tests/sources/test_ocr.py](../tests/sources/test_ocr.py.md) (line 8, import)
- [tests/sources/test_pdf_extract.py](../tests/sources/test_pdf_extract.py.md) (line 6, import)
- [tests/translate/test_terminology.py](../tests/translate/test_terminology.py.md) (line 11, import)
- [tests/translate/test_translation.py](../tests/translate/test_translation.py.md) (line 14, import)

## Top-level constants

- `DOCUMENT_VERSION`
- `PROBE_MODELS`
- `PROBE_SOURCE_TEXT`
- `SOURCE_IDENTITY`
- `SOURCE_KIND`
- `SYNTHETIC_TEXT`
- `TRANSLATE_MODELS`

## Classes and functions

- **function `_ensure_utf8_stdio`** [L18-24]: `def _ensure_utf8_stdio() -> None` - Force UTF-8 stdout/stderr regardless of caller environment/console encoding.
- **function `_write_source_file`** [L39-43]: `def _write_source_file(output_dir: Path) -> Path`
- **function `_build_document`** [L46-86]: `def _build_document(source_uri: str, input_hash: str = None) -> Document`
- **function `cmd_demo`** [L89-139]: `def cmd_demo(output_dir: str, config_path: str = None) -> int`
- **function `cmd_inspect`** [L142-168]: `def cmd_inspect(document_path: str) -> int`
- **function `cmd_extract_pdf`** [L171-198]: `def cmd_extract_pdf(input_path: str, language: str, output_dir: str) -> int`
- **function `cmd_ocr_pdf`** [L201-250]: `def cmd_ocr_pdf(input_path: str, document_path: str, language: str, output_dir: str, tesseract: str, tessdata_dir: str = None, pages=None, timeout: float = 30.0) -> int`
- **function `_load_structure_json`** [L253-272]: `def _load_structure_json(path)` - Strict JSON for source decisions and derived structure consumers.
- **function `cmd_structure`** [L275-331]: `def cmd_structure(document_path: str, output: str, ocr_path: str = None, decisions_path: str = None, boundaries_path: str = None, previous_path: str = None) -> int`
- **function `cmd_inspect_structure`** [L334-365]: `def cmd_inspect_structure(structure_path: str) -> int`
- **function `cmd_terminology`** [L368-501]: `def cmd_terminology(structure_path: str, glossary_path: str, output: str, memory_path: str = None, action_path: str = None) -> int`
- **function `cmd_probe_provider`** [L508-578]: `def cmd_probe_provider(provider: str, output_dir: str) -> int`
- **function `_open_runtime_controls`** [L584-613]: `def _open_runtime_controls(control_store_path, task_id, max_calls, hard_list_usd, *, stage, provider, model, document_id, unit_id, protected_paths)` - Open (or create) a control store and build its budget/cache for one call site.
- **function `cmd_translate_unit`** [L616-745]: `def cmd_translate_unit(structure_path: str, glossary_path: str, unit_id: str, profile: str, provider: str, output_dir: str, control_store: str = None, task_id: str = None, max_calls: int = 3, hard_list_usd: float = 0.01, model_config_path: str = None) -> int`
- **function `cmd_semantic_review`** [L748-881]: `def cmd_semantic_review(structure_path: str, glossary_path: str, draft_path: str, provider: str, output_dir: str, control_store: str = None, task_id: str = None, max_calls: int = 3, hard_list_usd: float = 0.01, model_config_path: str = None) -> int`
- **function `_load_optional_json`** [L884-885]: `def _load_optional_json(path)`
- **function `_protect_output`** [L888-912]: `def _protect_output(out_path, extra_inputs, structure=None)` - Refuse writing inside the package/tests tree or colliding with input files.
- **function `cmd_human_review_render`** [L915-968]: `def cmd_human_review_render(structure_path: str, glossary_path: str, draft_path: str, review_path: str, output_dir: str) -> int`
- **function `cmd_human_review_decide`** [L971-1038]: `def cmd_human_review_decide(structure_path: str, glossary_path: str, draft_path: str, review_path: str, decision_path: str, previous_path: str, output_dir: str) -> int`
- **function `cmd_human_review_export`** [L1041-1105]: `def cmd_human_review_export(structure_path: str, glossary_path: str, draft_path: str, review_path: str, record_path: str, output_dir: str) -> int`
- **function `cmd_evaluate_pilot`** [L1108-1145]: `def cmd_evaluate_pilot(manifest_path: str, output_dir: str) -> int`
- **function `cmd_runtime_status`** [L1148-1175]: `def cmd_runtime_status(control_store_path: str, task_id: str) -> int`
- **function `main`** [L1178-1346]: `def main(argv=None) -> int`

