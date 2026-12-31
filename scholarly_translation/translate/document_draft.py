"""Automated whole-document drafts, driven by the canonical translation
backend (Session F/G). No source or scholarly approval is inferred beyond
the single, explicitly-logged auto-accept decision described below.

PDF jobs flow: pdf_extract.extract_pdf -> (auto-accept the sole digital
candidate per page, since this simple flow offers no OCR/alternative to
choose between) -> segmentation.build_structure -> export_pdf.export_pdf.
EPUB jobs flow the same way through epub_extract.extract_epub ->
segmentation.build_structure (digital-text origin) ->
export_epub.export_epub_from_document_structure, reusing the identical
canonical schema-2 structure (Session G: the EPUB digital-text schema
session already made segmentation/translation/review_qa/document_state
origin-agnostic; this module only had to stop refusing the upload and
plug in the matching extractor/exporter).

Per chapter: translate its units (using profile/style, persistent
document state, current chapter context and local translation state) ->
(quality-mode-gated) per-unit semantic review -> chapter-level QA ->
book-notebook update used by the *next* chapter. A job with a configured
model runs through chapter_pipeline.py; Auto/mock mode is a flat loop here.
"""
from __future__ import annotations

import filecmp
import json
import math
import os
import re
import secrets
import shutil
import threading
import time
from dataclasses import replace as _dc_replace
from datetime import datetime, timezone
from pathlib import Path

from . import chapter_pipeline
from . import job_blocks
from . import term_correction
from ..review import review_salvage
from ..sources import scanned_ocr
from ..core import target_languages
from . import user_glossary
from . import context_strategy
from ..core import document_structure
from ..sources import epub_extract
from ..sources import pdf_extract
from ..core import segmentation
from ..core.work_journal import WorkJournal
from ..core.source_reading import text_hash
from ..export.common import ExportError
from ..core.formal_checks import run_formal_checks
from ..export.epub import export_epub_from_document_structure as _export_epub
from ..export.pdf import export_pdf as _export_pdf
from .glossary import new_store as _new_glossary_store
from ..models import catalog as model_catalog
from ..models import timing
from ..models.adapter import OpenAIConfigurationError
from ..models.config import ModelConfigError, ModelConfiguration
from ..budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path
from .translation import (
    TranslationBudgetError,
    TranslationRequestError,
    build_translation_request,
    run_translation,
)
from .translation_profiles import SUPPORTED_PROFILE_IDS

MAX_FILE_BYTES = 25 * 1024 * 1024
MAX_SOURCE_CHARS = 3_000_000
MAX_PAGES = 2_000
# No code-level budget ceiling (user decision): the user's own per-document limit
# is the cap. A positive finite budget is mandatory for paid (configured) runs.
BUDGET_REQUIRED_MESSAGE = "יש להגדיר תקציב מרבי למסמך (מספר חיובי) לפני תרגום בתשלום."
MIN_CHAPTER_CHARS = 1500
_JAPANESE_CHAPTER_RE = re.compile(r"\u7b2c\s*\S+?\s*[\u90e8\u7ae0]")
LANGUAGES = {"auto", "en", "fr", "ja"}
QUALITY_MODES = {"fast", "checked", "thorough"}
MODEL_CHOICES = {"auto", "configured"}

# Fast = no review at all; Checked = risk-based unit review + chapter QA;
# Thorough = unit review on every unit + chapter QA. Exactly the mapping
# the Session F contract specifies onto review_qa.py's own policies.
_QUALITY_POLICIES = {
    "fast": {"unit_review": "off", "chapter_qa": "off"},
    "checked": {"unit_review": "risk_based", "chapter_qa": "on"},
    "thorough": {"unit_review": "all", "chapter_qa": "on"},
}
class DocumentDraftError(ValueError):
    pass


_LANGUAGE_WORD_RE = re.compile(r"\b(?:les|des|une|dans|pour|avec|est|qui)\b")
_CJK_RE = re.compile(r"[぀-ヿ一-鿿]")


def _detect_language(document) -> str:
    sample = "\n".join(p.source_text or "" for p in document.pages)[:10000]
    # By share: an English book that quotes a Japanese word or a French title stays English.
    # (These words are about a tenth of running French.)
    if len(_CJK_RE.findall(sample)) >= max(1, 0.1 * sum(ch.isalpha() for ch in sample)):
        return "ja"
    if len(_LANGUAGE_WORD_RE.findall(sample.lower())) >= max(3, 0.03 * len(sample.split())):
        return "fr"
    return "en"


def _auto_accept_decisions(document, unit_policy=None, ocr_bundle=None):
    """Resolve each page's sole usable (digital) candidate automatically.

    This simple flow offers no OCR and no alternative source candidate to
    choose between, so there is no real choice for a human to make; the
    uploading user, by starting translation, is the accepting human. A page
    with no usable digital text (e.g. scanned, no extractable text) is left
    unresolved -- same unsupported spirit as before, surfaced later as a
    clear error if it leaves the whole document with no translatable text.
    """
    draft_structure = segmentation.build_structure(document, ocr_bundle=ocr_bundle, unit_policy=unit_policy)
    decisions = {}
    for reading in draft_structure["readings"]:
        if reading["status"] == "resolved":
            continue
        usable = next((c for c in reading["alternatives"] if c["usable"]), None)
        if usable is None:
            continue
        reason = ("single available digital-extraction candidate; automatically accepted by "
                  "the simple upload-and-translate flow (no OCR offered, no alternative to choose between)")
        if usable["origin"] == "ocr":
            reason = ("scanned page with no digital text: the OCR reading (local Tesseract%s) is the only "
                      "usable candidate; accepted by the simple flow and flagged for OCR-aware review"
                      % (", model-reviewed" if usable["provenance"]["stage"] != "local-ocr@1" else ""))
        decisions[reading["page_id"]] = {
            "origin": usable["origin"], "candidate_hash": usable["candidate_hash"],
            "actor": "simple-upload-flow (initiating user)", "actor_kind": "human", "reason": reason,
        }
    if not decisions:
        return draft_structure
    return segmentation.build_structure(document, ocr_bundle=ocr_bundle, decisions=decisions,
                                        previous=draft_structure, unit_policy=unit_policy)


def source_kind_for(path):
    suffix = Path(path).suffix.lower()
    if suffix == ".epub":
        return "epub"
    if suffix == ".pdf":
        return "pdf"
    raise DocumentDraftError("ניתן לתרגם קובצי PDF או EPUB בלבד כרגע.")


_EPUB_ERROR_MESSAGES = {
    "empty_chapters": "קובץ ה־EPUB פגום: קובצי הפרקים בתוכו ריקים (נראה שהומר באופן חלקי). השתמשו בקובץ ה־EPUB המקורי.",
    "empty_spine": "קובץ ה־EPUB פגום: רשימת הפרקים (spine) ריקה ולא נמצאו בו קובצי פרקים. השתמשו בקובץ ה־EPUB המקורי.",
    "drm": "קובץ ה־EPUB מוגן בהגנת DRM ולא ניתן לתרגום. השתמשו בגרסה ללא הגנה.",
    "bad_spine_item": "קובץ ה־EPUB פגום: רשימת הפרקים מפנה לקובץ חסר או שאינו XHTML. השתמשו בקובץ ה־EPUB המקורי.",
    "no_text": "קובץ ה־EPUB אינו מכיל טקסט הניתן לתרגום.",
}


def chapter_groups(structure, units):
    """Pure partition of ``units`` (document order) into contiguous groups.

    Units with an enclosing chapter/part node are grouped by the chapter it names
    (a repeated heading continues it). When no unit has one and the structure is of
    EPUB ("digital-text") origin, each spine document (``page_id``) is a
    boundary and documents shorter than ``MIN_CHAPTER_CHARS`` merge forward
    into the next group (a small final group merges backward). Other
    chapter-less structures (PDF) remain a single run."""
    keys, index = [], context_strategy.structure_index(structure)
    for unit in units:
        node = context_strategy.find_enclosing_chapter_node(structure, unit, index)
        keys.append(_chapter_label(node) if node else None)
    if units and all(key is None for key in keys) and _is_epub_structure(structure):
        return _spine_groups(units)
    groups, current_key, current = [], object(), []
    for unit, key in zip(units, keys):
        if current and key != current_key:
            groups.append(current)
            current = []
        current_key, current = key, current + [unit]
    if current:
        groups.append(current)
    return _join_bare_headings(structure, groups)


def _chapter_label(node):
    """What names a chapter: its number when it has one, so a running header ("Chapter 1 The War",
    repeated on every page) continues the chapter it names."""
    text = " ".join((node.get("text") or "").casefold().split())
    numbered = _JAPANESE_CHAPTER_RE.match(text)
    if numbered:
        return numbered.group(0)
    word, _, rest = text.partition(" ")
    number = document_structure._HEADING_NUMBER_RE.match(rest)
    return word + " " + number.group(0) if number else text or node["node_id"]


def _join_bare_headings(structure, groups):
    """A group without any text of its own (a contents line, a part title) joins the next group."""
    kinds = {n["node_id"]: n["kind"] for n in structure.get("nodes", [])}
    bare = chapter_pipeline.HEADING_KINDS | {"page_furniture"}
    has_text = {l["unit_id"] for l in structure.get("unit_node_links", [])
                if not l["node_ids"] or any(kinds.get(i) not in bare for i in l["node_ids"])}
    joined, pending = [], []
    for group in groups:
        pending = pending + group
        if any(unit["unit_id"] in has_text for unit in group):
            joined.append(pending)
            pending = []
    if pending:
        joined[-1:] = [joined[-1] + pending] if joined else [pending]
    return joined


def _is_epub_structure(structure):
    for reading in structure.get("readings", []):
        selected = reading.get("selected") or {}
        origins = {selected.get("origin")} | {a.get("origin") for a in reading.get("alternatives", [])}
        if "digital-text" in origins:
            return True
    return False


def _spine_groups(units):
    runs = []
    for unit in units:
        if runs and runs[-1][0] == unit["page_id"]:
            runs[-1][1].append(unit)
        else:
            runs.append((unit["page_id"], [unit]))
    groups, pending = [], []
    for _, run in runs:
        pending = pending + run
        if sum(len(u.get("text") or u.get("source_text") or "") for u in pending) >= MIN_CHAPTER_CHARS:
            groups.append(pending)
            pending = []
    if pending:
        if groups:
            groups[-1] = groups[-1] + pending
        else:
            groups.append(pending)
    return groups


def _planned_structure(path, language, configuration, document=None, ocr_bundle=None):
    """Structure for a planned run: default units unless an actual unit is too
    large for the configured translator's output; only then re-segment with
    the narrower unit policy (default structures stay byte-identical)."""
    document = document if document is not None else extract_document(path, language)
    structure = structure_from_document(document, ocr_bundle=ocr_bundle)
    if chapter_pipeline.units_fit_translator(structure, configuration):
        return structure
    return structure_from_document(document, unit_policy=chapter_pipeline.unit_policy_for(configuration),
                                   ocr_bundle=ocr_bundle)


def extract_document(path, language="auto"):
    """Validated schema-3 extraction with the source language resolved (no OCR yet)."""
    path = Path(path)
    if not path.is_file() or not 0 < path.stat().st_size <= MAX_FILE_BYTES:
        raise DocumentDraftError("בחרו קובץ תקין עד 25 MB.")
    kind = source_kind_for(path)
    if language not in LANGUAGES:
        raise DocumentDraftError("שפת מקור לא נתמכת.")
    resolved_language = language if language != "auto" else "en"
    try:
        if kind == "epub":
            document = epub_extract.extract_epub(path, resolved_language)
        else:
            document = pdf_extract.extract_pdf(path, resolved_language)
    except epub_extract.EpubExtractionError as exc:
        hebrew = _EPUB_ERROR_MESSAGES.get(getattr(exc, "code", None))
        if hebrew:
            raise DocumentDraftError(hebrew) from None
        raise DocumentDraftError(f"לא ניתן לקרוא את הקובץ: {exc}") from None
    except pdf_extract.ExtractionError:
        raise DocumentDraftError("לא ניתן לפתוח את קובץ ה־PDF. ייתכן שהוא פגום, ריק או מוגן בסיסמה.") from None
    if len(document.pages) > MAX_PAGES:
        raise DocumentDraftError(f"המסמך מוגבל כרגע ל־{MAX_PAGES:,} עמודים/פרקים.")
    total_chars = sum(len(p.source_text or "") for p in document.pages)
    if total_chars > MAX_SOURCE_CHARS:
        raise DocumentDraftError(f"המסמך ארוך מדי כרגע. המגבלה היא {MAX_SOURCE_CHARS:,} תווי מקור.")
    if language == "auto":
        document = _dc_replace(document, language=_detect_language(document))
    return document


def structure_from_document(document, unit_policy=None, ocr_bundle=None):
    """Canonical structure from an extracted document (and its OCR bundle, if any)."""
    kind = document.source_kind
    try:
        structure = _auto_accept_decisions(document, unit_policy=unit_policy, ocr_bundle=ocr_bundle)
    except segmentation.StructureError as exc:
        raise DocumentDraftError(f"מבנה המסמך אינו תקין: {exc}") from None
    if not structure["units"]:
        if kind == "epub":
            raise DocumentDraftError("קובץ ה־EPUB אינו מכיל טקסט הניתן לתרגום.")
        if ocr_bundle:
            raise DocumentDraftError("לא נמצא טקסט בעמודי ה־PDF, גם אחרי זיהוי הטקסט (OCR).")
        raise DocumentDraftError("ה־PDF מכיל עמודים סרוקים ללא טקסט. נדרש OCR לפני התרגום.")
    return structure


def extract_structure(path, language="auto", unit_policy=None, ocr_bundle=None):
    """Extract a PDF or EPUB into the canonical schema-2 document_structure,
    with every resolvable page's sole candidate auto-accepted. Raises
    DocumentDraftError for anything invalid, oversized, or with no
    extractable text at all (same spirit as the historical OCR-required
    message). EPUB uses the same "digital-text" source-evidence origin and
    the same segmentation/translation pipeline as PDF -- no second,
    EPUB-specific interpretation of structure."""
    return structure_from_document(extract_document(path, language), unit_policy, ocr_bundle)


def validate_settings(settings):
    profile = settings.get("profile", "scholarly")
    quality = settings.get("quality", "fast")
    language = settings.get("language", "auto")
    budget = settings.get("budget_usd")
    model_choice = settings.get("model", "auto")
    model_config_data = settings.get("model_config")
    # Always True with a configured model; saved jobs of the removed per-unit path hold False.
    automation = settings.get("automation", False)
    ocr_review = settings.get("ocr_review", "vision")
    if ocr_review not in ("vision", "off"):
        raise DocumentDraftError("הגדרת בדיקת ה־OCR אינה תקינה.")
    font_id = settings.get('font_id')
    if font_id is not None:
        from ..export.common import list_pdf_fonts
        if not isinstance(font_id, str) or font_id not in {f['id'] for f in list_pdf_fonts() if f['available']}:
            raise DocumentDraftError('בחרו פונט PDF זמין מהרשימה.')
    overlap = settings.get("overlap_chapters", False)
    meaning = settings.get("meaning_review", False)
    if type(overlap) is not bool or type(meaning) is not bool:
        raise DocumentDraftError("הגדרות תרגום לא תקינות.")
    if type(automation) is not bool:
        raise DocumentDraftError("הגדרת האוטומציה חייבת להיות בוליאנית.")
    if profile not in SUPPORTED_PROFILE_IDS:
        raise DocumentDraftError("בחרו פרופיל תרגום נתמך (אקדמי/ספרותי).")
    if quality not in QUALITY_MODES:
        raise DocumentDraftError("בחרו רמת בדיקה נתמכת.")
    if language not in LANGUAGES:
        raise DocumentDraftError("הגדרות תרגום לא תקינות.")
    target = settings.get("target_language", target_languages.DEFAULT)
    if target not in target_languages.available():
        raise DocumentDraftError("בחרו שפת יעד נתמכת.")
    if target != target_languages.DEFAULT and model_choice != "configured":
        raise DocumentDraftError("תרגום לשפת יעד שאינה עברית זמין רק עם מודל מוגדר (API).")
    if language == target:
        raise DocumentDraftError("שפת המקור זהה לשפת היעד.")
    budget_valid = (type(budget) in (int, float) and not isinstance(budget, bool)
                    and math.isfinite(budget) and budget > 0)
    if model_choice == "configured":
        # Paid runs and previews: an explicit positive finite budget is mandatory.
        if not budget_valid:
            raise DocumentDraftError(BUDGET_REQUIRED_MESSAGE)
    elif budget is None:
        # Auto/mock mode makes no paid calls, so it needs no user budget; the
        # internal value is inert and never enforced against real spend.
        budget = 2.0
    elif not budget_valid:
        raise DocumentDraftError(BUDGET_REQUIRED_MESSAGE)
    if model_choice not in MODEL_CHOICES:
        raise DocumentDraftError("בחרו מודל נתמך.")
    meaning = meaning and model_choice == "configured" and quality != "fast"
    if model_choice == "configured":
        if not isinstance(model_config_data, dict):
            raise DocumentDraftError("יש לצרף קובץ תצורת מודל כדי להשתמש במודל מוגדר.")
        try:
            configuration = ModelConfiguration.from_dict(model_config_data)
            if meaning and chapter_pipeline.MEANING_ROLE not in configuration.models:   # a saved book keeps its own
                model_config_data = _with_meaning_reviewer(configuration)
        except ModelConfigError as exc:
            raise DocumentDraftError(f"קובץ תצורת המודל אינו תקין: {exc}") from None
        if "translator" not in configuration.models:
            raise DocumentDraftError("קובץ תצורת המודל חייב להגדיר תפקיד translator.")
    return {
        "profile": profile, "quality": quality, "language": language,
        "budget_usd": float(budget), "model": model_choice, "model_config": model_config_data,
        "automation": automation or model_choice == "configured",
        'font_id': font_id, "ocr_review": ocr_review,
        # Hebrew jobs keep their historical settings shape (no key = Hebrew).
        **({"target_language": target} if target != target_languages.DEFAULT else {}),
        **({"overlap_chapters": True} if overlap and model_choice == "configured" else {}),
        **({"meaning_review": True} if meaning else {}),
    }


def _with_meaning_reviewer(configuration):
    """The model configuration with the stronger first reviewer (MEANING-REVIEW), at the native OpenAI provider."""
    provider, model = "openai", "gpt-6.2-sol"
    data, entry = configuration.to_dict(), model_catalog.resolve(provider, model)
    native = next((pid for pid, d in configuration.providers.items() if d.provider_type == provider and not d.base_url), None)
    if native is None:
        native = provider if provider not in data["providers"] else "openai-native"
        data["providers"][native] = {"type": provider, "credential_env": "OPENAI_API_KEY"}
    data["models"][chapter_pipeline.MEANING_ROLE] = {"provider": native, "model": model, "capabilities": {
        "context_window": entry.context_window, "usable_context_tokens": entry.context_window,
        "max_output_tokens": entry.max_output_tokens}}
    return ModelConfiguration.from_dict(data).to_dict()


def _check_source_differs(document, settings):
    """A detected source language equal to the target language cannot be translated."""
    if getattr(document, "language", None) == target_languages.settings_code(settings):
        raise DocumentDraftError("שפת המקור זהה לשפת היעד.")


def _write_json(path, value):
    # Flushed to disk before the replace: an unflushed replace survives a power loss
    # as a zero-filled job.json, and the job then disappears from the library.
    temp = path.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as handle:
        handle.write(json.dumps(value, ensure_ascii=False))     # no indent: ten times slower on a whole book
        handle.flush()
        os.fsync(handle.fileno())
    for attempt in range(20):
        try:
            return os.replace(temp, path)
        except PermissionError:   # Windows: another reader (Drive sync, antivirus) holds the file for a moment
            if attempt == 19:
                raise
            time.sleep(.1)


def _build_translations_mapping(units):
    return {
        u["unit_id"]: {"text": u["target_text"] or u["source_text"], "approved": u["approved"], "status": u["status"]}
        for u in units
    }


def _partial_translations_mapping(job):
    """Translated units plus every not-yet-translated unit in its source text."""
    translations = _build_translations_mapping(job["units"])
    for unit in job["structure"]["units"]:
        translations.setdefault(unit["unit_id"], {"text": unit["text"], "approved": False, "status": "untranslated"})
    return translations


def render_download(job, kind, source_path=None, font_id=None, partial=False):
    """Rebuild the translated document in the job's target language (see ``_render_download``)."""
    with target_languages.use(target_languages.settings_code(job.get("settings"))):
        return _render_download(job, kind, source_path, font_id, partial)


def _render_download(job, kind, source_path=None, font_id=None, partial=False):
    """Rebuild the translated document from the job's current (possibly
    human-edited) unit texts; never a frozen completion-time snapshot.

    PDF is a pure re-render from ``structure`` text (no original bytes
    needed). EPUB rebuilds the original archive byte-for-byte except for
    translated text, so it needs the original upload's bytes; callers
    must pass ``source_path`` (the job folder's persisted ``source.epub``)
    for an EPUB job.

    ``kind="html"`` is accepted for any completed job (PDF or EPUB source)
    and renders a self-contained HTML page from the same structure and
    translations mapping; an explicit ``font_id`` (else the job's stored
    PDF font) is embedded, ``None`` uses a system font stack.
    """
    if kind != "html" and kind != job.get("source_kind", "pdf"):
        raise DocumentDraftError("סוג הורדה לא תואם את קובץ המקור.")
    if partial:
        if job["status"] == "completed" or not job.get("units") or not job.get("structure"):
            raise DocumentDraftError("אין תרגום חלקי להורדה.")
        translations = (_build_translations_mapping(job["units"]) if kind == "epub"
                        else _partial_translations_mapping(job))
    elif job["status"] not in ("completed",) or not job.get("units"):
        raise DocumentDraftError("עדיין אין תוצאה להורדה.")
    else:
        translations = _build_translations_mapping(job["units"])
    if kind == "html":
        from ..export.html import export_html as _export_html
        try:
            return _export_html(job["structure"], translations, title=job["filename"],
                                font_id=font_id if font_id is not None else job.get('settings', {}).get('font_id'))
        except ExportError as exc:
            raise DocumentDraftError(f"בניית ה-HTML נכשלה: {exc}") from None
    if kind == "epub":
        if source_path is None:
            raise DocumentDraftError("קובץ ה־EPUB המקורי אינו זמין להורדה.")
        try:
            result = _export_epub(source_path, job["structure"], translations)
        except ExportError as exc:
            raise DocumentDraftError(f"בנייית ה-EPUB נכשלה: {exc}") from None
        return result.content
    try:
        result = _export_pdf(job["structure"], translations, title=job["filename"],
                             font_id=font_id if font_id is not None else job['settings'].get('font_id'))
    except ExportError as exc:
        raise DocumentDraftError(f"בנייית ה-PDF נכשלה: {exc}") from None
    return result.content


class DocumentJobs:
    """One active document worker; durable local results. A document started or continued meanwhile
    waits in line (status "waiting") and starts by itself when the slot is free. The line is in memory
    only, like the keys: after a restart its documents wait for the user."""

    def __init__(self, root, adapter_factory=None, user_glossary_path=None):
        self.root = Path(root) / "documents"
        self.adapter_factory = adapter_factory
        # USER-TERMS: the personal glossary; each job keeps a snapshot of its target's terms.
        self.user_glossary_path = user_glossary_path
        self._job_adapter_factories = {}
        self.lock = threading.RLock()
        self.active = None
        self._waiting = []       # job ids in line, the next one first
        self._auto_retries = {}  # job_id -> token of a scheduled automatic resume (None while deciding)

    def _folder(self, job_id):
        if not isinstance(job_id, str) or not re.fullmatch(r"[a-f0-9]{32}", job_id):
            raise DocumentDraftError("מסמך לא נמצא.")
        return self.root / job_id

    def get(self, job_id):
        path = self._folder(job_id) / "job.json"
        with self.lock:
            if not path.is_file():
                raise DocumentDraftError("מסמך לא נמצא.")
            job = json.loads(path.read_text(encoding="utf-8"))
            active = self.active == job_id
            waiting = job_id in self._waiting
        if job["status"] == "waiting" and not waiting:
            job["status"], job["error"] = "interrupted", "התוכנה נסגרה לפני שהגיע תורו של המסמך. המשיכו אותו, והוא ייכנס שוב לתור."
        if job["status"] in ("queued", "reading", "translating", "reviewing", "rebuilding") and not active:
            job["status"], job["error"] = "interrupted", "ההרצה הופסקה. התוצאות שכבר נשמרו זמינות; לא בוצע ניסיון אוטומטי נוסף."
        controls = self._folder(job_id) / 'controls.sqlite3'
        if controls.is_file():
            try:
                with ControlStore(controls, create=False) as store:
                    job['budget_status'] = store.status(job_id)
                    job['remaining_budget_usd'] = store.remaining_list_usd(job_id)
                    job['estimated_cost_usd'] = job['budget_status']['list_estimated_spent_usd']
            except RuntimeControlsError:
                pass  # Worker may not have created its first task yet.
        if job['status'] == 'completed' and job.get('progress'):
            job['progress']['percentage'] = 100
        return job

    def _persist(self, job):
        with self.lock:
            _write_json(self._folder(job["job_id"]) / "job.json", job)

    def queue_position(self, job_id):
        """``(place in line or None, how many documents wait)``."""
        with self.lock:
            return (self._waiting.index(job_id) + 1 if job_id in self._waiting else None), len(self._waiting)

    def _launch(self, job):
        """Run ``job`` now, or put it in line (the lock is held). A stopped document that is about to
        resume by itself keeps the slot."""
        job_id = job["job_id"]
        if self.active or job_id not in self._auto_retries and (self._auto_retries or self._waiting):
            job["status"], job["stage_label"] = "waiting", "ממתין בתור"
            self._persist(job)
            self._waiting.append(job_id)
        else:
            self._begin(job)

    def _begin(self, job):
        job_id = job["job_id"]
        self._persist(job)
        self.active = job_id
        threading.Thread(target=self._run, args=(job, self.source_path(job_id, job["source_kind"])), daemon=True).start()

    def _start_next(self):
        with self.lock:
            while self._waiting and not self.active and not self._auto_retries:
                job_id = self._waiting.pop(0)
                try:
                    job = json.loads((self._folder(job_id) / "job.json").read_text(encoding="utf-8"))
                    job["status"], job["stage_label"] = "queued" if job["structure"] is None else "translating", None
                    self._begin(job)
                except (OSError, ValueError, KeyError):
                    continue        # a damaged record does not hold the others

    def start(self, path, settings, paid_confirm=False, adapter_factory=None):
        settings = validate_settings(settings)
        if settings["model"] == "configured" and paid_confirm is not True:
            raise DocumentDraftError("נדרש אישור לשליחת המסמך לספק המודל המוגדר.")
        if settings["model"] == "configured" and self.adapter_factory is None and adapter_factory is None:
            configuration = ModelConfiguration.from_dict(settings["model_config"])
            roles = chapter_pipeline._resolve_required_roles(configuration, settings["quality"])
            try:
                for _, definition in roles.values():
                    definition.require_credential(os.environ)
            except ModelConfigError as exc:
                raise DocumentDraftError(str(exc)) from None
        source_kind = source_kind_for(path)
        user_terms = []
        if self.user_glossary_path is not None:
            try:
                user_terms = user_glossary.for_target(user_glossary.load(self.user_glossary_path),
                                                      target_languages.settings_code(settings))
            except user_glossary.UserGlossaryError as exc:
                raise DocumentDraftError(str(exc)) from None
        with self.lock:
            job_id = secrets.token_hex(16)
            folder = self._folder(job_id)
            folder.mkdir(parents=True, exist_ok=False)
            source_path = folder / f"source.{source_kind}"
            if source_kind in ("pdf", "epub"):
                # PDF export is a pure re-render from structure text; EPUB
                # export rebuilds the original archive byte-for-byte except
                # for translated text, so the original upload must outlive
                # the transient upload path for later downloads/re-renders.
                shutil.copyfile(path, source_path)
            job = {
                "schema_version": 2, "stage": "document-draft@2", "job_id": job_id,
                "filename": Path(path).name, "source_kind": source_kind, "settings": settings,
                "status": "queued",
                "stage_label": None, "completed_units": 0, "total_units": 0, "chapter_progress": None,
                "units": [], "structure": None, "approved": False, "source_reviewed": False,
                "revision": 0, "created_at": datetime.now(timezone.utc).isoformat(),
                "error": None, "estimated_cost_usd": 0.0,
                "export_limitations": [], "export_page_count": 0, "review_notes": [],
                "chapter_qa_results": [], "document_state": None, "user_terms": user_terms,
            }
            self._job_adapter_factories[job_id] = adapter_factory or self.adapter_factory
            self._launch(job)
        return {"job_id": job_id}

    def source_path(self, job_id, source_kind):
        """The persisted original upload for a completed EPUB job's export,
        or None if this job has no persisted original (e.g. PDF, which
        never needs one)."""
        candidate = self._folder(job_id) / f"source.{source_kind}"
        return candidate if candidate.is_file() else None

    def _translation_adapter(self, request):
        if self.adapter_factory is not None:
            return self.adapter_factory("translator", request)
        return None  # let run_translation build the real adapter from provider_definition

    def _target_settings(self, job_id):
        try:
            return self.get(job_id).get("settings")
        except Exception:
            return None

    def _run(self, job, path):
        with target_languages.use(target_languages.settings_code(job.get("settings"))):
            return self._run_body(job, path)

    def _read_document(self, job, path):
        job["status"], job["stage_label"] = "reading", "קריאת המסמך"
        self._persist(job)
        document = extract_document(path, job["settings"]["language"])
        _check_source_differs(document, job["settings"])
        ocr_bundle = self._read_scanned_pages(job, path, document) if document.source_kind == "pdf" else None
        if job["settings"]["model"] == "configured":
            structure = _planned_structure(path, job["settings"]["language"],
                                           ModelConfiguration.from_dict(job["settings"]["model_config"]),
                                           document=document, ocr_bundle=ocr_bundle)
        else:
            structure = structure_from_document(document, ocr_bundle=ocr_bundle)
        job["structure"] = structure

    def _run_body(self, job, path):
        """A new job from its file, or a resumed one from its saved structure: finished journal steps
        replay with no provider call and units already recorded are not added again."""
        store = None
        resumed = job["structure"] is not None
        try:
            if not resumed:
                self._read_document(job, path)
            structure = job["structure"]
            page_number_by_id = {r["page_id"]: r["page_number"] for r in structure["readings"]}
            units = sorted(
                structure["units"],
                key=lambda u: (page_number_by_id[u["page_id"]], u["source_char_start"]),
            )
            job["total_units"] = len(units)
            self._persist(job)

            configuration = (
                ModelConfiguration.from_dict(job["settings"]["model_config"])
                if job["settings"]["model"] == "configured" else None
            )
            glossary = job.get("glossary") or _new_glossary_store()

            job["status"], job["stage_label"] = "translating", "מתרגם"
            self._persist(job)

            if configuration is None:
                self._run_auto_mode(job, structure, glossary, units)
            else:
                store_path = validate_store_path(self._folder(job["job_id"]) / "controls.sqlite3")
                if resumed and not store_path.is_file():
                    raise DocumentDraftError('לא נמצאה בקרת התקציב המקורית; ההמשך נעצר ללא שליחה.')
                store = ControlStore(store_path, create=True)
                # Before planning: a plan over the budget stops there, and the user's decision needs the journal.
                WorkJournal(self._folder(job["job_id"]) / "journal.sqlite3").close()
                chapter_pipeline.execute_document_chapters(
                    job, structure, glossary, units, configuration, store, self._folder(job["job_id"]), self._persist,
                    self._job_adapter_factories.get(job["job_id"], self.adapter_factory))

            job["status"], job["stage_label"] = "rebuilding", "בניית המסמך המתורגם"
            self._persist(job)
            translations = _build_translations_mapping(job["units"])
            if job["source_kind"] == "epub":
                result = _export_epub(self._folder(job["job_id"]) / "source.epub", structure, translations)
            else:
                result = _export_pdf(structure, translations, title=job["filename"], font_id=job['settings'].get('font_id'))
            job["export_limitations"] = result.limitations
            job["export_page_count"] = getattr(result, "page_count", 0)

            job["status"], job["stage_label"] = "completed", "הושלם"
        except DocumentDraftError as exc:
            job["status"], job["error"] = "failed", str(exc)
        except (TranslationRequestError, TranslationBudgetError) as exc:
            job["status"], job["error"] = "failed", f"התרגום נעצר: {exc}"
        except chapter_pipeline.PipelinePaused:
            job["status"], job["stage_label"] = "paused", "מושהה — התוצאות נשמרו"
        except chapter_pipeline.ChapterPipelineError as exc:
            job["status"], job["error"] = "failed", f"התרגום האוטומטי נעצר: {exc}"
        except OpenAIConfigurationError as exc:
            job["status"], job["error"] = "failed", f"תצורת הספק שגויה: {exc}"
        except RuntimeControlsError as exc:
            job["status"], job["error"] = "failed", f"בקרת התקציב/המטמון נכשלה: {exc}"
        except Exception:
            job["status"], job["error"] = "failed", "התרגום לא הושלם. בדקו חיבור, הרשאת המודל ומפתח API. התוצאה החלקית נשמרה."
        finally:
            if store is not None:
                store.close()
            self._auto_retries[job["job_id"]] = None
            try:
                self._persist(job)
            finally:
                with self.lock:
                    self.active = None
        self._auto_continue(job)
        self._start_next()

    def _read_scanned_pages(self, job, path, document):
        """OCR stage for scanned PDF pages (None when every page has digital text):
        local Tesseract, then -- for configured models with ocr_review "vision" --
        one journaled, budgeted vision-review call per page."""
        pages = scanned_ocr.scanned_pages(document)
        if not pages:
            return None
        folder = self._folder(job["job_id"])
        settings = job["settings"]

        def progress(label):
            def report(done, total):
                job["ocr_progress"] = {"phase": label, "done": done, "total": total}
                if done == total or done % 5 == 0:
                    self._persist(job)
            return report

        job["stage_label"] = "זיהוי טקסט (OCR) בעמודים סרוקים"
        self._persist(job)
        try:
            bundle = scanned_ocr.run_local_ocr(path, document, folder, progress("ocr"))
        except scanned_ocr.ScannedOcrError as exc:
            raise DocumentDraftError(str(exc)) from None
        if settings["model"] == "configured" and settings.get("ocr_review", "vision") == "vision":
            bundle = self._vision_review(job, bundle, document, progress("vision"))
        (folder / "ocr" / "bundle.json").write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
        summary = scanned_ocr.ocr_summary(bundle)
        job["ocr_summary"] = summary
        for page_number in summary["disagreement_pages"]:
            exception = {"type": "ocr_vision_disagreement", "page": page_number}
            if exception not in job.setdefault("exceptions", []):
                job["exceptions"].append(exception)
        for page_number in summary["errors"]:
            exception = {"type": "ocr_page_failed", "page": page_number}
            if exception not in job.setdefault("exceptions", []):
                job["exceptions"].append(exception)
        job.pop("ocr_progress", None)
        self._persist(job)
        return bundle

    def _vision_review(self, job, bundle, document, progress):
        settings = job["settings"]
        configuration = ModelConfiguration.from_dict(settings["model_config"])
        selection, _ = configuration.resolve("translator")
        folder = self._folder(job["job_id"])
        # The task's call policy is fixed by its first call; units do not exist yet, so a
        # scanned job's call limit comes from its page count (the pipeline honours it).
        settings.setdefault("max_calls", len(document.pages) * 24 + 64)
        shared_cap = max(sel.capabilities.max_output_tokens or 4096 for sel in configuration.models.values())
        job["stage_label"] = "בדיקת ה־OCR בעזרת המודל"
        self._persist(job)
        store = ControlStore(validate_store_path(folder / "controls.sqlite3"), create=True)
        try:
            with WorkJournal(folder / "journal.sqlite3", create=True) as journal:
                def run_call(entry, prompt):
                    cap = scanned_ocr.vision_output_cap(entry, selection.capabilities.max_output_tokens)
                    parsed, replay = chapter_pipeline._controlled(
                        job["job_id"], "translator", scanned_ocr.VISION_STAGE, prompt, configuration, cap,
                        store, journal, settings["budget_usd"], settings["max_calls"], shared_cap,
                        lambda result: scanned_ocr.parse_vision_text(result.text),
                        {"page": entry["page_number"], "image": entry["image_hash"],
                         "ocr": text_hash(entry["transcription"])},
                        self._job_adapter_factories.get(job["job_id"], self.adapter_factory))
                    job["local_replays"] = job.get("local_replays", 0) + int(replay)
                    job["budget_status"] = store.status(job["job_id"])
                    return parsed
                return scanned_ocr.review_with_vision(bundle, document.language, run_call, selection.model, progress)
        finally:
            store.close()

    def _run_auto_mode(self, job, structure, glossary, units):
        """Auto/mock mode: no configured provider, so no real cost and no
        real Hebrew text -- kept as the original simple flat translation
        loop (no persistent budget/cache, no document state/chapter QA
        wiring, all of which exist only to control and connect *real*
        provider spend)."""
        for index, unit in enumerate(units):
            request = build_translation_request(
                structure, glossary, unit["unit_id"], job["settings"]["profile"], "mock", "mock-translation-1",
            )
            adapter = self._translation_adapter(request)
            draft = run_translation(request, adapter=adapter, budget=None)
            job["units"].append({
                "unit_id": unit["unit_id"], "order": index, "page_id": unit["page_id"],
                "chapter_node_id": draft["chapter_node_id"], "source_text": unit["text"],
                "target_text": draft["draft_text"] or "", "translation_note": draft["translation_note"],
                "status": draft["status"], "findings": draft["findings"],
                "document_state_version": draft["document_state_version"],
                "approved": False, "human_edited": False, "review": None,
            })
            job["completed_units"] = index + 1
            self._persist(job)

        policies = _QUALITY_POLICIES[job["settings"]["quality"]]
        if policies["unit_review"] != "off":
            job["status"], job["stage_label"] = "reviewing", "בבדיקה"
            self._persist(job)
            # The mock's placeholder text is deliberately not Hebrew: there is nothing to review.
            job["review_notes"].append("מצב Auto/ללא ספק מוגדר: בדיקת מקטעים נדלגה (אין תרגום עברי אמיתי לבדוק).")
        if policies["chapter_qa"] == "on":
            job["status"], job["stage_label"] = "reviewing", "בבדיקת פרקים"
            self._persist(job)
            job["review_notes"].append("מצב Auto/ללא ספק מוגדר: בדיקת פרקים נדלגה (אין תרגום עברי אמיתי לבדוק).")

    def blocker(self, job_id, job=None):
        """Why this automation job cannot continue and the user's choices, or None."""
        job = job or self.get(job_id)
        folder = self._folder(job_id)
        controls, journal_path = folder / "controls.sqlite3", folder / "journal.sqlite3"
        if not job.get("settings", {}).get("automation") or not controls.is_file() or not journal_path.is_file():
            return None
        try:
            with ControlStore(controls, create=False) as store, WorkJournal(journal_path, create=False) as journal:
                return job_blocks.diagnose(job, store, journal)
        except (RuntimeControlsError, ValueError):
            return None

    def decide(self, job_id, option_id, value=None):
        """Apply the user's explicit choice for the current block. Sends nothing;
        the caller resumes afterwards."""
        folder = self._folder(job_id)
        controls, journal_path = folder / "controls.sqlite3", folder / "journal.sqlite3"
        with self.lock:
            if self.active == job_id:
                raise DocumentDraftError("מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.")
            job = self.get(job_id)
            if job["status"] == "completed" or not controls.is_file() or not journal_path.is_file():
                raise DocumentDraftError("אין חסימה שדורשת החלטה בעבודה זו.")
            try:
                with ControlStore(controls, create=True) as store, WorkJournal(journal_path, create=False) as journal:
                    job_blocks.apply_decision(job, store, journal, option_id, value)
            except job_blocks.BlockDecisionError as exc:
                raise DocumentDraftError(str(exc)) from None
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            self._persist(job)
        job = self.get(job_id)
        job["blocker"] = self.blocker(job_id, job)
        return job

    def recheck_saved_reviews(self, job_id):
        """Re-read saved review/QA answers with the current parser (no provider call)
        and reopen chapters whose results changed; the caller resumes afterwards."""
        with target_languages.use(target_languages.settings_code(self._target_settings(job_id))):
            return self._recheck_saved_reviews(job_id)

    def _recheck_saved_reviews(self, job_id):
        folder = self._folder(job_id)
        journal_path = folder / "journal.sqlite3"
        with self.lock:
            if self.active is not None:
                raise DocumentDraftError("מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.")
            job = self.get(job_id)
            if not job["settings"].get("automation") or not journal_path.is_file() or not job.get("chapter_groups"):
                raise DocumentDraftError("אין תשובות בקורת שמורות לבדיקה בעבודה זו.")
            with WorkJournal(journal_path, create=False) as journal:
                report = review_salvage.recheck_saved_reviews(job, journal)
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            self._persist(job)
        job = self.get(job_id)
        job["blocker"] = self.blocker(job_id, job)
        job["recheck_report"] = report
        return job

    def cross_chapter_review(self, job_id):
        """Prepare a cross-chapter review (name table + windows of chapters) for an existing
        notebook job. Sends nothing to any provider: the job is left paused and the normal
        ``resume`` runs the review."""
        folder = self._folder(job_id)
        journal_path = folder / "journal.sqlite3"
        with self.lock:
            if self.active is not None:
                raise DocumentDraftError("מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.")
            job = self.get(job_id)
            if (not job.get("settings", {}).get("automation") or not job.get("book_notebook")
                    or not journal_path.is_file()):
                raise DocumentDraftError("הבדיקה הרוחבית זמינה רק לעבודה אוטומטית עם מחברת ספר.")
            try:
                report = chapter_pipeline.enable_cross_review(job)
            except chapter_pipeline.ChapterPipelineError as exc:
                raise DocumentDraftError(str(exc)) from None
            job["status"], job["stage_label"] = "paused", "ממתין לבדיקה רוחבית"
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            self._persist(job)
        job = self.get(job_id)
        job["blocker"] = self.blocker(job_id, job)
        job["cross_review_report"] = report
        return job

    def apply_review_suggestions(self, job_id):
        """Reopen the finished chapters whose review suggestions were never applied. Sends
        nothing to any provider: the job is left paused and the normal ``resume`` corrects."""
        with self.lock:
            if self.active is not None:
                raise DocumentDraftError("מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.")
            job = self.get(job_id)
            try:
                report = chapter_pipeline.enable_review_suggestions(job)
            except chapter_pipeline.ChapterPipelineError as exc:
                raise DocumentDraftError(str(exc)) from None
            if not report["reopened_chapters"]:
                raise DocumentDraftError("אין בעבודה זו הצעות תיקון שעוד לא הוחלו.")
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            self._persist(job)
        job = self.get(job_id)
        job["blocker"] = self.blocker(job_id, job)
        job["suggestions_report"] = report
        return job

    def correct_term(self, job_id, source, target, expected_revision=None):
        """Correct one name or term inside this book. Without ``expected_revision`` only shows what
        would change; with it (the revision that preview saw) carries it out. Sends nothing: units
        that need the model are corrected by the normal ``resume``."""
        with self.lock, target_languages.use(target_languages.settings_code(self._target_settings(job_id))):
            if self.active is not None:
                raise DocumentDraftError("מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.")
            job = self.get(job_id)
            try:
                plan = term_correction.plan_correction(job, source, target)
            except term_correction.TermCorrectionError as exc:
                raise DocumentDraftError(str(exc)) from None
            if expected_revision is None:
                cost = None
                if plan["mode"] == "model" and plan["changes"]:
                    cost = term_correction.estimate(job, plan, ModelConfiguration.from_dict(job["settings"]["model_config"]))
                return dict(plan, revision=job["revision"], estimate=cost)
            if type(expected_revision) is not int or expected_revision != job["revision"]:
                raise DocumentDraftError("המסמך השתנה. רעננו את התוצאה לפני שמירה.")
            (self._folder(job_id) / f"revision-{job['revision']}.json").write_text(
                json.dumps(job, ensure_ascii=False), encoding="utf-8")
            term_correction.apply_correction(job, plan)
            if job.get("term_corrections") and job["status"] == "completed":
                job["status"], job["stage_label"] = "paused", "ממתין לתיקון מונח"
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            self._persist(job)
        job = self.get(job_id)
        job["blocker"] = self.blocker(job_id, job)
        return job

    def delete(self, job_id):
        """Permanently remove a saved job folder (source copy, translation, journal,
        cost log). Refused while that job is running. Sends nothing to any provider."""
        folder = self._folder(job_id)
        with self.lock:
            if self.active == job_id:
                raise DocumentDraftError("המסמך מתורגם כרגע. השהו אותו לפני המחיקה.")
            if not (folder / "job.json").is_file():
                raise DocumentDraftError("מסמך לא נמצא.")
            if folder.resolve().parent != self.root.resolve():
                raise DocumentDraftError("מסמך לא נמצא.")
            if job_id in self._waiting:
                self._waiting.remove(job_id)
            self._job_adapter_factories.pop(job_id, None)
            self._delete_uploaded_copies(folder)
            shutil.rmtree(folder)
        return {"deleted": job_id}

    def _delete_uploaded_copies(self, folder):
        """The browser's upload of the same file is a second copy of the source."""
        for source in folder.glob("source.*"):
            for copy in list((self.root.parent / "uploads").glob("*/*" + source.suffix)):
                if copy.is_file() and filecmp.cmp(source, copy, shallow=False):
                    shutil.rmtree(copy.parent)

    def pause(self, job_id):
        """Request a safe pause of a running automation job: the in-flight
        step finishes and persists its result, then the worker stops before any further
        provider call. Journal-flag only; ``resume`` is the actual job
        operation that continues the work. A job with no journal (not an
        automation job, or not yet started) has nothing to pause."""
        job = self.get(job_id)
        if not job['settings'].get('automation'):
            raise DocumentDraftError('השהיה זמינה במסלול האוטומטי בלבד.')
        journal_path = self._folder(job_id) / "journal.sqlite3"
        with WorkJournal(journal_path, create=True) as journal:
            journal.pause(job_id)
        self._auto_retries.pop(job_id, None)
        with self.lock:
            job = self.get(job_id)   # again: the worker may have finished meanwhile
            if job_id in self._waiting:
                self._waiting.remove(job_id)
            if self.active != job_id and job["status"] in (
                "waiting", "queued", "reading", "translating", "reviewing",
            ):
                job["status"], job["stage_label"] = "paused", "הופסק"
                self._persist(job)
        self._start_next()       # an automatic retry that was cancelled freed the slot
        return self.get(job_id)

    def resume(self, job_id, path=None, adapter_factory=None):
        """Resume a paused (or interrupted) automation job from its saved
        structure/units/document_state -- never from a fresh extraction.
        An already-completed job returns unchanged, making zero provider
        calls. ``adapter_factory`` may supply fresh memory-only credentials
        for this resume without changing the job's persisted configured
        model selection."""
        with self.lock:
            job = self.get(job_id)
            if job["status"] == "completed":
                return job
            if self.active == job_id or job_id in self._waiting:
                raise DocumentDraftError("המסמך כבר מתורגם או ממתין בתור.")
            if job["settings"]["model"] != "configured" or not job["settings"].get("automation"):
                raise DocumentDraftError("ניתן להמשיך רק עבודת אוטומציה שהתחילה עם מודל מוגדר.")
            journal_path = self._folder(job_id) / "journal.sqlite3"
            # Stopped before its structure existed (e.g. during OCR/vision review): rerun the
            # reading stage -- cached OCR pages and journaled vision answers are reused, not resent.
            rerun_reading = job["structure"] is None
            if not rerun_reading and not journal_path.is_file():
                raise DocumentDraftError("לא נמצא יומן עבודה להמשך.")
            if journal_path.is_file():
                with WorkJournal(journal_path, create=False) as journal:
                    journal.resume(job_id)
            controls = self._folder(job_id) / "controls.sqlite3"
            if controls.is_file():
                # No worker holds the slot: a call left in flight lost its outcome,
                # unless its answer reached the journal (the run settles that one by its real use).
                received = []
                if journal_path.is_file():
                    with WorkJournal(journal_path, create=False) as journal:
                        received = [step["event_id"] for step in journal.job_steps(job_id) if step["status"] == "received"]
                with ControlStore(controls, create=True) as store:
                    if job_blocks.store_has_task(store, job_id):
                        store.mark_interrupted(job_id, received)
            if adapter_factory is not None:
                self._job_adapter_factories[job_id] = adapter_factory
            job["status"], job["error"] = "translating", None
            self._launch(job)
        return {"job_id": job_id}

    def auto_retry_pending(self, job_id):
        """The stopped job is about to resume by itself (or that is being decided right now)."""
        return job_id in self._auto_retries

    def _auto_continue(self, job):
        try:
            self._schedule_auto_retry(job)
        finally:
            if self._auto_retries.get(job["job_id"]) is None:
                self._auto_retries.pop(job["job_id"], None)

    def _schedule_auto_retry(self, job):
        """Apply the user's standing rule (job_blocks.auto_decision) to a job that
        just stopped, then resume it after a short wait (job_blocks.auto_retry_delay);
        any other block waits for the user."""
        if job["status"] != "failed" or not job["settings"].get("automation"):
            return
        folder = self._folder(job["job_id"])
        controls, journal_path = folder / "controls.sqlite3", folder / "journal.sqlite3"
        if not controls.is_file() or not journal_path.is_file():
            return
        with self.lock:
            if self.active is not None:
                return
            try:
                # Writable (create=True; the file exists): settling the held charge writes.
                with ControlStore(controls, create=True) as store, WorkJournal(journal_path, create=False) as journal:
                    option = job_blocks.auto_decision(job, store, journal)
                    if option is None:
                        return
                    job_blocks.apply_decision(job, store, journal, option, auto=True)
            except (RuntimeControlsError, ValueError):
                return
            for transient in ("budget_status", "remaining_budget_usd", "estimated_cost_usd"):
                job.pop(transient, None)
            delay = job_blocks.auto_retry_delay(job)
            token = secrets.token_hex(8)
            job["status"], job["auto_retry"] = "paused", token
            job["stage_label"] = ("החיבור לספק נותק; ניסיון חוזר אוטומטי בעוד %d שניות"
                                  if job["decisions"][-1]["kind"] == "unknown_outcome"
                                  else "תשובת הספק נכשלה; ניסיון חוזר אוטומטי בעוד %d שניות") % delay
            self._persist(job)
            self._auto_retries[job["job_id"]] = token
        timer = threading.Timer(delay, self._auto_resume, (job["job_id"], token))
        timer.daemon = True
        timer.start()

    def _auto_resume(self, job_id, token):
        """Resume after the automatic wait, unless the user acted meanwhile (resumed,
        paused or decided otherwise) or another document holds the slot."""
        try:
            job = self.get(job_id)
            if job.get("auto_retry") != token or job["status"] != "paused":
                return
            with WorkJournal(self._folder(job_id) / "journal.sqlite3", create=False) as journal:
                if journal.is_paused(job_id):
                    return
            self.resume(job_id)
        except (DocumentDraftError, RuntimeControlsError, ValueError):
            pass   # the user resumes this one
        finally:
            if self._auto_retries.get(job_id) == token:
                self._auto_retries.pop(job_id, None)
            self._start_next()

    def preview(self, path, settings):
        """Thin cost/plan preview for a prospective automation run: no job
        is created, no provider/network/journal/budget side effects occur.
        Raises the same validation errors ``start`` would."""
        settings = validate_settings(settings)
        with target_languages.use(target_languages.settings_code(settings)):
            return self._preview(path, settings)

    def _preview(self, path, settings):
        if settings["model"] != "configured":
            raise DocumentDraftError("תצוגה מקדימה של עלות דורשת מודל מוגדר.")
        configuration = ModelConfiguration.from_dict(settings["model_config"])
        document = extract_document(path, settings["language"])
        _check_source_differs(document, settings)
        if document.source_kind == "pdf" and scanned_ocr.scanned_pages(document):
            return self._scanned_preview(document, settings, configuration)
        structure = _planned_structure(path, settings["language"], configuration, document=document)
        glossary = _new_glossary_store()
        page_number_by_id = {r["page_id"]: r["page_number"] for r in structure["readings"]}
        units = sorted(
            structure["units"], key=lambda u: (page_number_by_id[u["page_id"]], u["source_char_start"]),
        )
        try:
            groups = chapter_pipeline.fit_chapter_groups(
                structure, glossary, chapter_groups(structure, units), configuration,
                settings["quality"], settings["profile"],
            )
        except chapter_pipeline.ChapterPipelineError as exc:
            raise DocumentDraftError(f"לא ניתן לתכנן את התרגום עם המודלים שנבחרו: {exc}") from None
        chapters = []
        total_expected, total_conservative = 0.0, 0.0
        seconds = dict.fromkeys(("low_total_seconds", "expected_total_seconds", "high_total_seconds"), 0.0)
        for group in groups:
            unit_ids = [u["unit_id"] for u in group]
            preview = chapter_pipeline.estimate_preview(
                structure, glossary, unit_ids, configuration, settings["quality"], settings["profile"],
            )
            chapters.append(preview)
            total_expected += preview["expected_total_cost_usd"]
            total_conservative += preview["conservative_total_ceiling_usd"]
            for key in seconds:
                seconds[key] += preview[key]
        if (settings.get("overlap_chapters") and settings["quality"] != "fast"
                and len(groups) >= timing.OVERLAP_MIN_CHAPTERS):
            for key in seconds:
                seconds[key] *= timing.OVERLAP_TIME_SHARE / timing.PARALLEL_TIME_SHARE
        return {
            "chapter_count": len(groups), "chapters": chapters,
            "expected_total_cost_usd": total_expected,
            "conservative_total_ceiling_usd": total_conservative,
            "needed_budget_usd": chapter_pipeline.needed_budget(chapters),
            **seconds,
        }

    def _scanned_preview(self, document, settings, configuration):
        """Preview for a PDF with scanned pages: the text does not exist before OCR,
        so only the OCR/vision-review part is estimated; translation is planned after
        OCR against the same budget (over budget -> a decision for the user)."""
        from ..models.catalog import estimate_cost
        from ..models.timing import planned_seconds
        pages = scanned_ocr.scanned_pages(document)
        ready, reason = scanned_ocr.ocr_ready(document.language)
        review = settings.get("ocr_review", "vision") == "vision"
        expected = ceiling = 0.0
        seconds = dict.fromkeys(("low", "expected", "high"), 0.0)
        if review:
            selection, definition = configuration.resolve("translator")
            image = scanned_ocr.IMAGE_TOKEN_ALLOWANCE
            for usage, bound in (({"input": 1500 + image, "output": 1500}, False),
                                 ({"input": 3000 + image, "output": 4096}, True)):
                quote = estimate_cost(definition.provider_type, selection.model, usage,
                                      custom_rates=selection.capabilities.custom_pricing)
                if quote is None:
                    raise DocumentDraftError("אין מחיר ידוע למודל עבור בדיקת ה־OCR.")
                if bound:
                    ceiling = quote["cost_usd"] * len(pages)
                    seconds = {name: value * len(pages) for name, value in planned_seconds(
                        definition.provider_type, selection.model, usage["input"], usage["output"]).items()}
                else:
                    expected = quote["cost_usd"] * len(pages)
        return {
            "scanned": True, "scanned_pages": len(pages), "total_pages": len(document.pages),
            "ocr_ready": ready, "ocr_problem": reason, "vision_review": review,
            "chapter_count": 0, "chapters": [],
            "expected_total_cost_usd": expected, "conservative_total_ceiling_usd": ceiling,
            "needed_budget_usd": ceiling,
            **{f"{name}_total_seconds": value for name, value in seconds.items()},
        }

    def review(self, job_id, unit_index, target_text, expected_revision):
        with self.lock:
            return self._review_locked(job_id, unit_index, target_text, expected_revision)

    def _review_locked(self, job_id, unit_index, target_text, expected_revision):
        with target_languages.use(target_languages.settings_code(self._target_settings(job_id))):
            return self._review_locked_body(job_id, unit_index, target_text, expected_revision)

    def _review_locked_body(self, job_id, unit_index, target_text, expected_revision):
        with self.lock:
            if self.active == job_id:
                raise DocumentDraftError("המתינו לסיום התרגום לפני עריכה.")
        job = self.get(job_id)
        if job["status"] != "completed" or type(unit_index) is not int or not 0 <= unit_index < len(job["units"]):
            raise DocumentDraftError("מקטע זה אינו זמין לעריכה.")
        if type(expected_revision) is not int or expected_revision != job["revision"]:
            raise DocumentDraftError("המסמך השתנה. רעננו את התוצאה לפני שמירה.")
        if not isinstance(target_text, str) or not target_text.strip() or len(target_text) > 30000:
            raise DocumentDraftError("יש להזין טקסט תקין עד 30,000 תווים למקטע.")
        folder = self._folder(job_id)
        revision = job["revision"] + 1
        (folder / f"revision-{job['revision']}.json").write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
        unit_record = job["units"][unit_index]
        unit_record["target_text"], unit_record["human_edited"] = target_text, True
        unit_record['review_stale'] = True
        unit_record['findings'] = run_formal_checks(unit_record['source_text'], target_text,
                                                  unit_record.get('source_language', 'en'))
        job['quality_status'] = 'edited_draft_review_stale'
        job["revision"] = revision
        self._persist(job)
        return job
