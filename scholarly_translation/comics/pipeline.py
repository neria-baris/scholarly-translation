"""COMIC pipeline and CLI (audit/contracts/comic_translation.md).

Per page: local detection -> recognition call -> reconcile -> capacities -> translation
call -> fit -> at most one shorten call -> re-fit -> render. Every model call goes through
``chapter_pipeline._controlled`` (journaled, budgeted, replayed on rerun) with the
state in ``<out>/.state/``. Outputs: ``pages/NNN.png``, ``comic.cbz``, ``comic.pdf``,
``comic.json``, ``review.html`` and the untouched ``originals/NNN.png``.

    python -m scholarly_translation.comics.pipeline INPUT --out DIR --source-language en|es|fr|ja
        --target he [--model mock|configured --model-config PATH] [--budget-usd 1.0]
        [--pages 1-5,8] [--notebook PATH]
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import hashlib
import html
import io
import json
import os
import re
import sys
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

from PIL import Image, ImageOps

from ..translate import chapter_pipeline
from . import model as comic_model
from . import review as comic_review
from . import edit as comic_edit
from ..app_paths import atomic_write_text
from ..budget.reasoning_budget import review_reasoning_headroom
from ..core import target_languages
from . import records
from ..translate.job_blocks import AUTO_ACCEPT_BELOW_USD, AUTO_ACCEPT_MAX_STREAK, AUTO_RETRY_DELAYS
from ..models.adapter import OpenAIConfigurationError, TextGenerationResult, build_translation_adapter
from ..models.config import ModelConfigError, ModelConfiguration, load_model_configuration
from ..budget.runtime_controls import ControlStore, RuntimeControlsError, validate_store_path
from ..translate.translation import TranslationBudgetError
from ..core.work_journal import WorkJournal

IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp")
ROLE, REVIEW_ROLE, RECOGNIZER_ROLE = "translator", "semantic_reviewer", "comic_recognizer"
RECOGNITION_STAGE, TRANSLATION_STAGE, SHORTEN_STAGE = "comic-recognition", "comic-translation", "comic-shorten"
REVIEW_STAGE, CORRECTION_STAGE, REREAD_STAGE = "comic-review", "comic-correction", "comic-reread"
LOCATE_STAGE = "comic-sign-locate"
PLACEMENT_STAGE = "comic-placement"
READING_STAGES = (RECOGNITION_STAGE, PLACEMENT_STAGE)     # what the page-ahead reader calls
MAX_CALLS = 20000                 # task call ceiling (fixed per task; the budget is the real limit)
DEFAULT_OUTPUT_TOKENS = 16384
PDF_RENDER_SCALE = 2.0
MAX_MEMBER_BYTES = 200 * 1024 * 1024
MOCK_MODEL = "mock-translation-1"
MOCK_TRANSLATION = "[תרגום-דמה %d]"   # conspicuous placeholder (glyphs the Hebrew font has), never a translation
MOCK_SHORTENED = "[קצר-דמה %d]"
MOCK_CONFIG = {"schema_version": 1, "providers": {"mock": {"type": "mock"}},
               "models": {role: {"provider": "mock", "model": MOCK_MODEL,
                                 "capabilities": {"context_window": 200000, "usable_context_tokens": 200000,
                                                  "max_output_tokens": DEFAULT_OUTPUT_TOKENS}}
                          for role in ("translator", "semantic_reviewer", "chapter_qa")}}
_FATAL = (OpenAIConfigurationError, ModelConfigError)


_PDFIUM = threading.Lock()        # the PDF library serves one thread at a time


class ComicPipelineError(Exception):
    """User-facing reason why a comic cannot be processed."""


# ---------------------------------------------------------------- stages

def default_stages():
    """The real detection and typesetting modules (imported when first needed)."""
    from . import detect as comic_detect
    from . import typeset as comic_typeset
    return SimpleNamespace(
        DETECT_VERSION=comic_detect.DETECT_VERSION, TYPESET_VERSION=comic_typeset.TYPESET_VERSION,
        detect_candidates=comic_detect.detect_candidates, snap_region=comic_detect.snap_region,
        Balloons=comic_detect.Balloons,
        font_for=comic_typeset.font_for, min_font_px=comic_typeset.min_font_px,
        erase_balloons=comic_typeset.erase_balloons, trim_to_ink=comic_typeset.trim_to_ink,
        capacity=comic_typeset.capacity, fit=comic_typeset.fit, render_page=comic_typeset.render_page)


# ---------------------------------------------------------------- input loading

def natural_key(name):
    return [(0, int(part), "") if part.isdigit() else (1, 0, part) for part in re.split(r"(\d+)", name.casefold())]


def parse_pages(spec, total=None):
    """``"1-5,8"`` -> sorted set of 1-based page numbers (None = all pages)."""
    if spec is None or not str(spec).strip():
        return None
    pages = set()
    for part in str(spec).split(","):
        part = part.strip()
        match = re.fullmatch(r"(\d+)(?:\s*-\s*(\d+))?", part)
        if not match:
            raise ComicPipelineError("bad --pages value %r (use e.g. 1-5,8)" % part)
        first = int(match.group(1))
        last = int(match.group(2) or first)
        if first < 1 or last < first:
            raise ComicPipelineError("bad page range %r" % part)
        pages.update(range(first, (last if total is None else min(last, total)) + 1))
    if total is not None:
        pages = {p for p in pages if p <= total}
        if not pages:
            raise ComicPipelineError("--pages selects no page (the comic has %d)" % total)
    return pages


def _decode_image(raw):
    try:
        image = Image.open(io.BytesIO(raw))
        image.load()
    except Exception as exc:
        raise ComicPipelineError("cannot read an image (%s)" % type(exc).__name__) from None
    image = ImageOps.exif_transpose(image)
    if image.mode in ("RGBA", "LA", "P"):
        rgba = image.convert("RGBA")
        background = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        return Image.alpha_composite(background, rgba).convert("RGB")
    return image.convert("RGB")


def _png_bytes(image):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def _safe_member(name):
    if "\\" in name:
        name = name.replace("\\", "/")
    path = PurePosixPath(name)
    if not path.parts or path.is_absolute() or ".." in path.parts:
        return False
    return ":" not in path.parts[0]


def open_input(path, stack):
    """List of ``(name, load)`` pages of ``path`` in natural order; ``load()`` returns
    ``(rgb image, source bytes)``. Archives are read in memory, nothing is extracted."""
    path = Path(path)
    if path.is_dir():
        files = sorted((p for p in path.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES),
                       key=lambda p: natural_key(p.name))
        return [(p.name, (lambda p=p: _from_file(p))) for p in files]
    if not path.is_file():
        raise ComicPipelineError("input not found: %s" % path)
    suffix = path.suffix.lower()
    if suffix in IMAGE_SUFFIXES:
        return [(path.name, lambda: _from_file(path))]
    if suffix in (".cbz", ".zip"):
        try:
            archive = stack.enter_context(zipfile.ZipFile(path))
        except zipfile.BadZipFile:
            raise ComicPipelineError("not a readable zip/cbz archive") from None
        members = sorted((i for i in archive.infolist()
                          if not i.is_dir() and i.filename.lower().endswith(IMAGE_SUFFIXES)
                          and _safe_member(i.filename) and i.file_size <= MAX_MEMBER_BYTES
                          and "__MACOSX" not in i.filename),
                         key=lambda i: natural_key(i.filename))
        return [(PurePosixPath(i.filename.replace("\\", "/")).name, (lambda i=i: _from_bytes(archive.read(i))))
                for i in members]
    if suffix == ".pdf":
        import pypdfium2
        with _PDFIUM:
            document = pypdfium2.PdfDocument(str(path))
            count = len(document)

        def close():
            with _PDFIUM:
                document.close()
        stack.callback(close)

        def render(index):
            with _PDFIUM:
                page = document[index]
                try:
                    image = page.render(scale=PDF_RENDER_SCALE).to_pil().convert("RGB")
                finally:
                    page.close()
            return image, _png_bytes(image)
        return [("%s-p%03d" % (path.stem, i + 1), (lambda i=i: render(i))) for i in range(count)]
    raise ComicPipelineError("unsupported input (use an image, a folder, .cbz/.zip or .pdf)")


def _from_file(path):
    return _from_bytes(path.read_bytes())


def _from_bytes(raw):
    return _decode_image(raw), raw


# ---------------------------------------------------------------- mock model

class MockComicAdapter:
    """No network: valid JSON derived from the request. Recognition answers one region per mark
    ("[source N]"); translation answers a conspicuous placeholder per region."""

    def __init__(self):
        self.calls = 0

    def generate(self, prompt_text, model):
        self.calls += 1
        text = str(prompt_text)
        if text.startswith("# Comic Independent Review"):
            return TextGenerationResult("mock_placeholder", json.dumps({"verdict": "PASS", "issues": []}),
                                        "not_metered", model, 0.0)
        if text.startswith("# Comic Source Re-reading") or text.startswith("# Comic Correction"):
            ids = [json.loads(line)["id"] for line in text.splitlines() if line.startswith('{"id"')]
            key, value = (("readings", "[source]") if text.startswith("# Comic Source")
                          else ("translations", MOCK_TRANSLATION % 0))
            body = {key: [{"id": i, "text": value} for i in ids]}
            return TextGenerationResult("mock_placeholder", json.dumps(body, ensure_ascii=False), "not_metered",
                                        model, 0.0)
        if text.startswith("# Comic Text Recognition"):
            count = int(re.search(r"numbered them 1 to (\d+)", text).group(1))
            body = {"regions": [{"marks": [n], "box": None, "kind": "speech", "text": "[source %d]" % n,
                                 "speaker": None, "speaker_gender": "unknown", "addressee_gender": "unknown",
                                 "order": n} for n in range(1, count + 1)],
                    "summary": "Mock page.", "characters": []}
        else:
            rows = [json.loads(line) for line in text.splitlines() if line.startswith('{"id"')]
            shorten = text.startswith("# Comic Shortening")
            template = MOCK_SHORTENED if shorten else MOCK_TRANSLATION
            body = {"translations": [{"id": row["id"], "text": template % row["order"], "note": ""} for row in rows],
                    "notebook": {"characters": [], "terms": []}, "summary": "Mock page."}
        return TextGenerationResult("mock_placeholder", json.dumps(body, ensure_ascii=False), "not_metered",
                                    model, 0.0)


def _mock_adapter_factory():
    adapter = MockComicAdapter()
    return (lambda role, descriptor: adapter), adapter


def _configured_adapter_factory():
    """Real provider adapters the way the web UI builds them: the key comes from the provider's
    ``credential_env`` environment variable, else from the saved key store (Windows)."""
    saved = {}

    def stored_key(definition):
        if os.environ.get(definition.credential_env or ""):
            return None
        if not saved:
            from ..models.key_store import default_key_store
            store = default_key_store()
            saved["loaded"] = ""     # marks the lookup done (provider ids cannot be "loaded")
            try:
                saved.update(store.load_all() if store is not None else {})
            except OSError:
                pass
        return saved.get(definition.provider_id) or None

    def factory(role, descriptor):
        definition = descriptor.provider_definition
        key = stored_key(definition) if definition.provider_type != "mock" else None
        return build_translation_adapter(
            descriptor.provider, descriptor.model, provider_definition=definition,
            max_output_tokens=descriptor.max_output_tokens, reasoning=descriptor.capabilities.reasoning,
            api_key=key)
    return factory


# ---------------------------------------------------------------- controlled calls

class _Context:
    def __init__(self, job_id, configuration, store, journal, budget_usd, adapter_factory, sleep, review=False,
                 review_unit="page", recheck=True):
        self.job_id, self.configuration, self.store, self.journal = job_id, configuration, store, journal
        self.budget_usd, self.adapter_factory, self.sleep = budget_usd, adapter_factory, sleep
        self.shared_cap = max(s.capabilities.max_output_tokens or 4096 for s in configuration.models.values())
        self.stopped = None
        self.review = review
        self.review_unit, self.recheck = review_unit, recheck
        self.editor = None
        self.placement_check = False
        self.right_to_left = None        # None: by the source language
        # reading the page (recognition, re-reading, sign location, placement) may use its own model
        self.recognizer_role = RECOGNIZER_ROLE if RECOGNIZER_ROLE in configuration.models else ROLE
        comic_review.parse_scope(review_unit)
        self.review_role = REVIEW_ROLE if REVIEW_ROLE in configuration.models else ROLE
        self.stages = None       # ``(stages, True/False)``: whose lost calls are this context's to recover

    @contextlib.contextmanager
    def reading_ahead(self):
        """This run's context for the thread that reads the next page: its own connections (sqlite's
        belong to one thread), the same budget and call record."""
        with ControlStore(self.store.path) as store, WorkJournal(self.journal.path) as journal:
            other = copy.copy(self)
            other.store, other.journal, other.stages = store, journal, (READING_STAGES, True)
            yield other

    def spent(self):
        try:
            status = self.store.status(self.job_id)
        except RuntimeControlsError:
            return 0.0
        return status["list_estimated_spent_usd"] + status["held_usd"]

    def release_stop(self, base):
        """The user's standing rule for a failed provider call: while this failure row has cost less
        than AUTO_ACCEPT_BELOW_USD, accept the held charge and lift the stop so the call can be
        resent. False when the stop is not a cheap failure (a person must decide)."""
        try:
            if not self.store.status(self.job_id)["stopped"]:
                return True
            if max(0.0, self.spent() - base) >= AUTO_ACCEPT_BELOW_USD:
                return False
            for call in self.store.uncertain_calls(self.job_id):
                self.store.user_settle(self.job_id, call["event_id"])
            self.store.user_resume(self.job_id)
            return True
        except RuntimeControlsError:
            return False

    def recover_lost(self):
        """A run that was killed, or an adapter that raised, leaves a call without an outcome, which
        blocks every later call. Under the same rule as ``release_stop`` its worst-case charge stays
        on the account and the step counts as failed, so the next attempt may be sent. False when
        there is no such call or it may have cost AUTO_ACCEPT_BELOW_USD or more."""
        lost = [s for s in self.journal.job_steps(self.job_id) if s["status"] in ("unknown", "dispatched")
                and (self.stages is None or (s["stage"] in self.stages[0]) == self.stages[1])]
        events = {s["event_id"] for s in lost} - {None}
        for event in events:
            with contextlib.suppress(RuntimeControlsError):      # already recorded as uncertain
                self.store.settle(event, token_usage={}, estimate="not_metered", outcome="interrupted")
        if not lost or sum(c["held_usd"] for c in self.store.uncertain_calls(self.job_id)
                           if c["event_id"] in events) >= AUTO_ACCEPT_BELOW_USD:
            return False
        for step in lost:
            self.journal.mark_failed(step["identity"], "the outcome of this call was lost; its cost hold is kept")
        return True

    def _steps(self, stage, cap, role):
        """``(row, dependencies)`` of the journaled steps of one stage, output limit and model."""
        model = self.configuration.resolve(role)[0].model
        return [(s, json.loads(s["dependencies_json"])["inputs"]) for s in self.journal.job_steps(self.job_id)
                if s["stage"] == stage and s["call_output_cap"] == cap and s["model"] == model]

    def _larger_cap(self, prompt, role, cap, wanted):
        """``cap`` raised towards ``wanted`` within the model's and the task's limits, when the
        request still fits the model's context."""
        selection, _ = self.configuration.resolve(role)
        raised = min(wanted, selection.capabilities.max_output_tokens or DEFAULT_OUTPUT_TOKENS, self.shared_cap)
        return raised if raised > cap and chapter_pipeline._fits(prompt, selection, raised) else cap

    def _first_cap(self, stage, prompt, dependencies, wanted_cap, role):
        """The first attempt's output limit, with room for the model's reasoning (it counts as output)."""
        selection, _ = self.configuration.resolve(role)
        cap = max(256, min(wanted_cap, selection.capabilities.max_output_tokens or DEFAULT_OUTPUT_TOKENS,
                           self.shared_cap))
        try:
            headroom = review_reasoning_headroom(selection)
        except ValueError:
            headroom = 0
        # An answer paid for without the added room (an earlier version) is replayed, not bought again.
        if not headroom or any(row["status"] in ("received", "validated", "completed")
                               and {k: v for k, v in inputs.items() if k != "attempt"} == dependencies
                               for row, inputs in self._steps(stage, cap, role)):
            return cap
        return self._larger_cap(prompt, role, cap, cap + headroom)

    def _was_truncated(self, stage, cap, role, deps):
        rows = [row for row, inputs in self._steps(stage, cap, role) if inputs == deps and row["raw_json"]]
        return bool(rows) and json.loads(rows[-1]["raw_json"])["status"] == "failed_truncated"

    def call(self, *arguments, **options):
        """``_call``; with a page-ahead reader at work, the other thread's open call is only running."""
        token = chapter_pipeline._HAS_PEERS.set(self.stages is not None)
        try:
            return self._call(*arguments, **options)
        finally:
            chapter_pipeline._HAS_PEERS.reset(token)

    def _call(self, stage, prompt, validator, dependencies, wanted_cap, role=ROLE):
        """One controlled call with the automatic retry rule: a failed, truncated or invalid answer
        is resent (a new attempt number gives a new identity) while this failure row has cost less
        than AUTO_ACCEPT_BELOW_USD and is shorter than AUTO_ACCEPT_MAX_STREAK; otherwise it raises.
        A cut-off answer is resent with twice the room; a first attempt whose room for reasoning is
        more than the budget has left is sent without that room."""
        dependencies = json.loads(json.dumps(dependencies))      # as the journal returns them
        cap = first = self._first_cap(stage, prompt, dependencies, wanted_cap, role)
        base, failures, attempt, skipped, waits = self.spent(), 0, 0, 0, 0
        while True:
            deps = dict(dependencies, attempt=attempt) if attempt else dict(dependencies)
            try:
                parsed, _ = chapter_pipeline._controlled(
                    self.job_id, role, stage, prompt, self.configuration, cap, self.store, self.journal,
                    self.budget_usd, MAX_CALLS, self.shared_cap, validator, deps, self.adapter_factory)
                return parsed
            except chapter_pipeline.PipelinePaused:
                raise
            except _FATAL:
                raise
            except TranslationBudgetError as exc:
                if "reservation limit" in str(exc) and wanted_cap < cap == first:
                    cap = wanted_cap
                    continue
                failures += 1
                # A stop left by an earlier failed call (e.g. a rerun) is lifted under the same rule.
                if failures > AUTO_ACCEPT_MAX_STREAK or not self.release_stop(base):
                    self.stopped = str(exc)
                    raise
            except (chapter_pipeline.ChapterPipelineError, comic_model.ComicModelError, RuntimeControlsError) as exc:
                message = str(exc)
                truncated = self._was_truncated(stage, cap, role, deps)
                if message.startswith("previous call failed"):
                    attempt += 1      # an earlier attempt of this row (a rerun): go on to the next one
                    if truncated:
                        cap = self._larger_cap(prompt, role, cap, cap * 2)
                    skipped += 1
                    if skipped > 10 * AUTO_ACCEPT_MAX_STREAK:
                        raise
                    continue
                if "unknown" in message and "refused" in message:
                    if self.recover_lost():
                        continue
                    if self.stages is None or waits >= 20:
                        raise
                    waits += 1       # the other thread's call: it is about to recover it
                    time.sleep(0.25)
                    continue
                if isinstance(exc, RuntimeControlsError) and not self.recover_lost():
                    raise
                failures += 1
                if (failures > AUTO_ACCEPT_MAX_STREAK or not self.release_stop(base)
                        or max(0.0, self.spent() - base) >= AUTO_ACCEPT_BELOW_USD):
                    raise
                invalid = isinstance(exc, comic_model.ComicModelError) or "validation failed" in message
                if not invalid and role != ROLE and role == self.recognizer_role and failures >= 2:
                    # the separate recognition model keeps failing at the provider: read the rest of
                    # the run with the translator's model instead of waiting on it
                    self.recognizer_role = role = ROLE
                    cap = first = self._first_cap(stage, prompt, dependencies, wanted_cap, role)
                    attempt += 1
                    continue
                delay = 0 if invalid else AUTO_RETRY_DELAYS[min(failures, len(AUTO_RETRY_DELAYS)) - 1]
                if delay:
                    self.sleep(delay)
                if truncated:
                    cap = self._larger_cap(prompt, role, cap, cap * 2)
                attempt += 1


def _cap(base, count, each):
    return base + count * each


# ---------------------------------------------------------------- page processing

def check_placement(ctx, stages, page, image, base_deps):
    """One vision call per page: does each region's frame enclose its own lettering? A region
    reported misplaced is re-measured at the corrected box (warning ``placement_fixed``); a
    failed check changes nothing (warning ``placement_check_failed``)."""
    numbers = [r["order"] for r in page["regions"]]
    try:
        verdict = ctx.call(
            PLACEMENT_STAGE, comic_model.placement_prompt(image, page),
            lambda result: comic_model.parse_placement(result.text, numbers),
            dict(base_deps, stage=comic_model.PLACEMENT_VERSION,
                 regions=[[r["order"], r["source_text"], r["bbox"]] for r in page["regions"]]),
            _cap(2048, len(numbers), 80), role=ctx.recognizer_role)
    except _FATAL:
        raise
    except (chapter_pipeline.ChapterPipelineError, comic_model.ComicModelError, TranslationBudgetError):
        page["warnings"].append("placement_check_failed")
        return
    width, height = image.size
    for region in page["regions"]:
        box = verdict.get(region["order"])
        if box is None:
            continue
        pixels = comic_model._pixel_box(box, width, height)
        try:
            candidate = stages.snap_region(image, pixels)
            records.validate_candidate(candidate, "snap", width, height)
        except Exception:
            region["warnings"].append("placement_snap_failed")
            continue
        region.update({key: candidate.get(key) for key in ("bbox", "interior", "background", "plain_background",
                                                            "line_height", "confidence", "balloon", "words")})
        region["source_box"] = pixels
        region["warnings"].append("placement_fixed")


def join_same_place(page, limit=0.5):
    """Two texts the recogniser placed on the same lettering are one balloon read in two parts:
    they become one text, so neither is lost. A repeated text is dropped."""
    kept = []
    for region in page["regions"]:
        first = next((k for k in kept if _iou(region["bbox"], k["bbox"]) >= limit), None)
        if first is None:
            kept.append(region)
            continue
        first["warnings"].append("joined_region")
        if records.wordless(region["source_text"]) or region["source_text"] in first["source_text"]:
            continue
        if records.wordless(first["source_text"]):
            first["source_text"], first["kind"] = region["source_text"], region["kind"]
        else:
            first["source_text"] += " " + region["source_text"]
    _renumber(page, kept)


def _renumber(page, regions):
    for number, region in enumerate(regions, 1):
        region["order"], region["region_id"] = number, records.region_id(page["index"], number)
    page["regions"] = regions


def split_joined_balloons(page, balloons):
    """One text the recogniser read across two drawn balloons is shared between them: it is cut at
    the sentence end nearest to the share of the letters in the first balloon. With no sentence
    end near it the region stays whole."""
    out = []
    for region in page["regions"]:
        out.append(region)
        if not _in_balloon(region):
            continue
        held = balloons.holding(region["bbox"])
        boxes = {area: balloons.text_box(area) for area, n in held.items() if n >= 6}
        parts = sorted(((box, balloons.length(area)) for area, box in boxes.items() if box
                        and _inside(box, region["bbox"]) >= 0.7
                        and not any(o is not region and _inside(o["bbox"], box) >= 0.5 or
                                    o is not region and _inside(box, o["bbox"]) >= 0.5 for o in page["regions"])),
                       key=lambda p: p[0][1] + p[0][3])
        text, total = region["source_text"], sum(n for _, n in parts)
        # one balloon holds letters enough for the whole text: the other area is drawn art
        if len(parts) != 2 or max(held.values()) >= 0.75 * len("".join(text.split())):
            continue
        ends = [m.end() for m in re.finditer(r"[.!?\u2026]+[\"\u00bb\u201d)]*(?=\s)", text)]
        aim = len(text) * parts[0][1] / total
        cut = min(ends, key=lambda e: abs(e - aim), default=None)
        if cut is None or abs(cut - aim) > 0.15 * len(text):
            region["warnings"].append("two_balloons")
            continue
        second = copy.deepcopy(region)
        for item, part, (box, _) in ((region, text[:cut], parts[0]), (second, text[cut:], parts[1])):
            item["source_text"], item["bbox"], item["source_box"] = part.strip(), list(box), list(box)
            item["warnings"].append("split_region")
        out.append(second)
    _renumber(page, out)


def _in_balloon(region):
    return region["plain_background"] and region["kind"] not in ("sfx", "sign") \
        and not records.wordless(region["source_text"])


def _inside(small, big):
    """Share of ``small`` that lies in ``big``."""
    ix = max(0, min(small[2], big[2]) - max(small[0], big[0]))
    iy = max(0, min(small[3], big[3]) - max(small[1], big[1]))
    return ix * iy / max(1, (small[2] - small[0]) * (small[3] - small[1]))


def measure_balloons(stages, page, image):
    """Regions of balloons measured from the drawn balloons, not from the model's boxes alone."""
    join_same_place(page)
    if not hasattr(stages, "Balloons") or not any(
            r["plain_background"] and r["kind"] != "sign" for r in page["regions"]):
        return
    balloons = stages.Balloons(image)
    for region in page["regions"]:             # a cry or a sound in a balloon of its own is balloon text
        held = balloons.holding(region["bbox"]) if region["kind"] == "sfx" and region["plain_background"] else {}
        box = balloons.text_box(max(held, key=held.get), least=3) if held else None
        if box and _inside(box, region["bbox"]) >= 0.7:
            region["kind"] = "speech"
    split_joined_balloons(page, balloons)
    regions = [r for r in page["regions"] if r["plain_background"] and r["kind"] not in ("sfx", "sign")]
    for region in balloons.measure(regions):   # its lettering is known now, wherever the model put it
        region["source_box"] = _union([region.get("source_box") or region["bbox"], region["bbox"]])


def _union(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]


def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union else 0.0


def apply_kinds(regions):
    """Lettering on an object (kind sign) is set on a backing patch, never as a balloon: the
    art around it must not be erased. Balloons keep the measured shape."""
    for region in regions:
        if region["kind"] == "sign":
            region["plain_background"], region["interior"] = False, None


def resolve_shared_words(regions):
    """A word claimed by several regions (a region's lettering grew into a neighbour's) belongs
    to the region whose recognised box (``source_box``) holds it deepest, else to the smallest
    region; the others drop it and their lettering box is rebuilt from the words they keep. A
    small balloon whose box lies in a much larger one (a caption around it) keeps its own words."""
    def area(b):
        return max(1, (b[2] - b[0]) * (b[3] - b[1]))

    def nested(small, big):
        a, b = small.get("source_box"), big.get("source_box")
        if not a or not b or area(a) > 0.5 * area(b):
            return False
        shared = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
        return shared >= 0.7 * area(a)

    def overlaps(w, other):
        ix = max(0, min(w[2], other[2]) - max(w[0], other[0]))
        iy = max(0, min(w[3], other[3]) - max(w[1], other[1]))
        return ix * iy >= 0.5 * min(area(w), area(other))

    def depth(box, w):
        if not box:
            return -1
        cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        return min(cx - box[0], box[2] - cx, cy - box[1], box[3] - cy)
    for region in regions:
        words = region.get("words")
        if not words:
            continue
        box, margin = region.get("source_box"), float(region.get("line_height") or 0)
        if box:   # a word far outside where the recogniser put this text is a neighbour's fragment
            near = [w for w in words if box[0] - margin <= (w[0] + w[2]) / 2 <= box[2] + margin
                    and box[1] - margin <= (w[1] + w[3]) / 2 <= box[3] + margin]
            words = near or words
        kept = []
        for w in words:
            rivals = [r for r in regions if r is not region and any(overlaps(w, o) for o in r.get("words") or [])]
            if not rivals:
                kept.append(w)
                continue
            contenders = [region] + rivals
            holding = [r for r in contenders if depth(r.get("source_box"), w) > 0]
            contenders = [r for r in contenders if not any(nested(h, r) for h in holding)]
            owner = max(contenders, key=lambda r: (depth(r.get("source_box"), w) > 0, depth(r.get("source_box"), w),
                                                  -area(r["bbox"])))
            if owner is region:
                kept.append(w)
        region["_kept"] = kept
    for region in regions:
        kept = region.pop("_kept", None)
        if kept is None or len(kept) == len(region["words"]) and kept == region["words"]:
            continue
        if not kept:
            region["words"] = []
            continue
        region["words"] = kept
        box = [min(w[0] for w in kept), min(w[1] for w in kept), max(w[2] for w in kept), max(w[3] for w in kept)]
        if area(box) >= 0.25 * area(region["bbox"]):        # never shrink to a speck
            region["bbox"] = box


def separate_regions(regions, gap=4, key="interior"):
    """Split the space between neighbouring regions by their actual lettering: a point of a
    region's text area (``key``) is kept only when it is at least as close to this region's
    words as to any other region's words (minus ``gap``). Bounding boxes of slanted or L-shaped
    lettering overlap; the words do not, so a small balloon next to a big one keeps its room.
    Of a row, the run nearest this region's own lettering is kept."""
    words = {id(r): r.get("words") or [r["bbox"]] for r in regions}
    for region in regions:
        interior = region.get(key)
        if not interior:
            continue
        own = words[id(region)]
        others = [(other, words[id(other)]) for other in regions if other is not region]
        if not others:
            continue
        rows = []
        for y, x0, x1 in interior["rows"]:
            near = [w for _, ws in others for w in ws if _gap_y(w, y) <= 4 * max(8, w[3] - w[1])]
            if not near:
                rows.append([y, x0, x1])
                continue
            step = max(1, (x1 - x0) // 120)
            mine, theirs = _by_height(own, y), _by_height(near, y)
            runs, start = [], None
            for x in range(x0, x1 + step, step):
                inside = x < x1 and _dist(mine, x) <= _dist(theirs, x) - gap
                if inside and start is None:
                    start = x
                elif not inside and start is not None:
                    runs.append((start, min(x, x1)))
                    start = None
            if not runs:
                continue
            centre = min(own, key=lambda w: _gap_y(w, y))
            cx = (centre[0] + centre[2]) / 2
            best = min(runs, key=lambda r: 0 if r[0] <= cx < r[1] else min(abs(cx - r[0]), abs(cx - r[1])))
            if best[1] > best[0]:
                rows.append([y, best[0], best[1]])
        region[key] = {"step": interior["step"], "rows": rows} if rows else None


def _gap_y(box, y):
    return max(box[1] - y, 0, y - box[3])


def _by_height(boxes, y):
    return sorted((_gap_y(b, y) ** 2, b[0], b[2]) for b in boxes)


def _dist(boxes, x):
    """Distance from ``x`` on a row to the nearest of its boxes (``_by_height``: nearest rows first)."""
    best = float("inf")
    for high, x0, x1 in boxes:
        if high >= best:
            break
        across = x0 - x if x < x0 else max(0, x - x1)
        best = min(best, across * across + high)
    return best ** 0.5


def make_room(regions):
    """``room``: the whole balloon area, kept off the neighbours, for text that does not fit
    the lettering shape."""
    for region in regions:
        if region.get("balloon"):
            region["room"] = {"step": region["balloon"]["step"], "rows": [list(r) for r in region["balloon"]["rows"]]}
    separate_regions(regions, key="room")


def should_mirror(mirror, source_language, target_code, right_to_left=None):
    """``auto``: mirror the page when a left-to-right comic is translated into a right-to-left
    language, so the panel grid is read right to left too (never for manga, already RTL)."""
    if mirror in (True, "yes"):
        return True
    if mirror in (False, "no"):
        return False
    if mirror != "auto":
        raise ComicPipelineError("mirror must be auto, yes or no")
    return target_languages.load(target_code).rtl and not comic_model.reads_right_to_left(source_language, right_to_left)


def _fit_region(stages, region, font, rtl, size, mirror=False):
    """Layout in output-page coordinates: on a mirrored page it is fitted to the mirrored region."""
    text = region["translation"]["text"]
    target = records.mirror_region(region, size[0]) if mirror else region
    layout = stages.fit(target, text, font, rtl, size[1], size[0])
    if layout.get("overflow") and target.get("room"):      # use the whole balloon before shrinking further
        roomy = stages.fit(dict(target, interior=target["room"]), text, font, rtl, size[1], size[0])
        if not roomy.get("overflow") or roomy["font_size"] > layout["font_size"]:
            layout = roomy
    region["layout"] = layout
    region["warnings"] = [w for w in region["warnings"] if w != "overflow"]
    if layout.get("overflow"):
        region["translation"]["status"] = "overflow"
        region["warnings"].append("overflow")
    else:
        region["translation"]["status"] = "ok"


def clear_captions(regions):
    """A sound's caption that would cover another text goes above its lettering instead of under it."""
    boxes = [(r, r["layout"]["box"]) for r in regions if r.get("layout") and not r.get("skip_layout")]

    def free(region, box):
        return not any(other is not region and box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3]
                       for other, b in boxes)
    for region, box in boxes:
        if region["layout"]["style"] == "subtitle" and not free(region, box):
            up = box[3] - region["bbox"][1] + 4
            higher = [box[0], box[1] - up, box[2], box[3] - up]
            if higher[1] >= 0 and free(region, higher):
                box[:] = higher             # the layout's own list
                for line in region["layout"]["lines"]:
                    line["y"] -= up


def is_art_text(region):
    """Lettering that belongs to the artwork rather than to a plain balloon or caption: sound
    effects, signs, labels, screens and any text set on art (a backing box or a subtitle)."""
    layout = region.get("layout") or {}
    return region.get("kind") in ("sfx", "sign") or layout.get("style") in ("box", "subtitle")


def leave_wordless(regions):
    """Lettering without a word ("?!", "100", a script the artist invented) stays as drawn: it is
    not sent to the translator, which would have to invent a meaning for it."""
    for region in regions:
        if records.wordless(region["source_text"]):
            region["as_drawn"] = region["skip_layout"] = True
            region["translation"] = {"text": region["source_text"], "status": "ok", "note": ""}


def _paste_unflipped(base, image, region):
    """The region's lettering of ``image`` put back readable on the mirrored page ``base``, where
    the patch does not show: lettering over drawn art stays mirrored with it."""
    width, height = image.size
    a, b = region["bbox"], region.get("source_box") or region["bbox"]     # slanted lettering: all of it
    box = (max(0, min(a[0], b[0]) - 2), max(0, min(a[1], b[1]) - 2),
           min(width, max(a[2], b[2]) + 2), min(height, max(a[3], b[3]) + 2))
    patch = image.crop(box)
    place = (width - box[2], box[1])

    def edge(part):
        part, (w, h) = part.convert("L"), part.size
        return b"".join(part.crop(side).tobytes() for side in
                        ((0, 0, w, 1), (0, h - 1, w, h), (0, 0, 1, h), (w - 1, 0, w, h)))
    seam = edge(patch) + edge(base.crop((*place, place[0] + patch.width, place[1] + patch.height)))
    if sum(v >= 200 for v in seam) >= 0.85 * len(seam):
        base.paste(patch, place)


def draw_footnotes(image, notes, pack=None):
    """Translator's footnotes for scene lettering kept in the original: a numbered marker beside
    the lettering and the notes, smallest readable size, in the page's bottom margin (or on a
    light strip at the bottom when the art reaches the edge). ``notes``: (region, shown region)."""
    from PIL import ImageDraw
    from . import typeset
    from ..export.common import reorder_bidi_line
    rtl = pack.rtl if pack else True
    width, height = image.size
    size = max(12, int(round(height * 0.012)))
    # a footnote quotes the original (accented Latin) next to Hebrew: a font with both scripts
    font = typeset._font(typeset.FONT_DIR / "davidlibre" / "DavidLibre-Regular.ttf", size)
    draw = ImageDraw.Draw(image)
    lines = []
    for number, (region, shown) in enumerate(notes, 1):
        marker = "*" * number if number <= 3 else "(%d)" % number
        x0, y0, x1, y1 = shown["bbox"]
        mark_font = typeset._font(typeset.FONT_DIR / "davidlibre" / "DavidLibre-Bold.ttf", int(size * 1.6))
        mw = mark_font.getlength(marker)
        mx = x0 - mw - 2 if rtl else x1 + 2
        draw.text((max(2, mx), max(2, y0 - size // 2)), marker, font=mark_font, fill=(20, 20, 20),
                  stroke_width=3, stroke_fill=(255, 255, 255))
        translation = region["translation"]
        note = region["source_text"]
        if any(ord(ch) >= 0x2E80 for ch in note):   # kana and kanji: neither the font nor the reader has them
            note = translation["text"]
        elif translation.get("footnote"):      # the meaning matters: add it
            note = "%s: %s" % (note, translation["text"])
        wrapped = typeset._wrap("%s %s" % (marker, note), font, rtl, lambda i: width - 24) or [note]
        lines.extend(wrapped)
    line_h = int(size * 1.35)
    block = line_h * len(lines) + 6
    gray = image.convert("L")
    # the empty margin under the art: white rows from the bottom up
    free = 0
    for y in range(height - 1, -1, -1):
        row = gray.crop((0, y, width, y + 1)).getdata()
        if sum(1 for v in row if v < 200) > 0.02 * width:
            break
        free += 1
    if free < block + 4:
        # no room: extend the page downwards, never paint over the art
        taller = Image.new("RGB", (width, height + block + 8 - free), (255, 255, 255))
        taller.paste(image, (0, 0))
        image, height = taller, taller.height
        draw = ImageDraw.Draw(image)
        free = block + 8
    top = height - free + max(0, (free - block) // 2)
    y = top + 3
    for line in lines:
        visual = reorder_bidi_line(line, rtl_paragraph=True) if rtl else line
        w = font.getlength(visual)
        x = width - 12 - w if rtl else 12
        draw.text((x, y), visual, font=font, fill=(20, 20, 20))
        y += line_h
    return image


def _render(stages, image, regions, mirror, editor=None, pack=None, locate=None, source_language=None):
    """Output page. Mirrored: the page is flipped, sound effects left in the art are put back
    unflipped (readable) at their mirrored place, and the mirrored regions are rendered. With an
    ``editor``, every piece of lettering in the art (sound effects, signs, labels, text on art) is
    re-lettered in place by an image model (on the output page, so the new text reads correctly);
    one whose edit fails keeps its backing patch or subtitle."""
    placed = [r for r in regions if r["layout"] is not None]
    width, height = image.size
    base = ImageOps.mirror(image) if mirror else image.copy()
    if mirror:
        for region in placed:
            # an unflipped sound effect is pasted back only when it stays as drawn; one that an
            # image model re-letters is edited on the mirrored art (a pasted patch leaves a seam)
            if region["layout"]["style"] == "subtitle" and editor is None:
                _paste_unflipped(base, image, region)
        for region in regions:
            if region.get("as_drawn") and region["plain_background"]:
                _paste_unflipped(base, image, region)
    shown = [records.mirror_region(r, width) for r in regions] if mirror else regions
    if editor is not None:
        # balloons are erased BEFORE the art is re-lettered, so a balloon's erase can never wipe
        # out new lettering an image edit just drew next to it
        erase = getattr(stages, "erase_balloons", None)
        if erase is not None:
            erase(base, shown)
        for region in placed:
            if not is_art_text(region) or not region.get("translation"):
                continue
            if region["translation"].get("keep_original"):
                region["edited"], region["edit_method"] = True, "kept-as-drawn"
                continue
            target = records.mirror_region(region, width) if mirror else region
            try:
                method = editor.edit(base, target, region["translation"]["text"], pack.name if pack else "Hebrew",
                                     pack.rtl if pack else True,
                                     (lambda img, reg, src=region["source_text"]: locate(img, reg, src)) if locate
                                     else None)
                region["edited"], region["edit_method"] = True, method
            except comic_edit.SignEditError as exc:
                region["warnings"].append("sign_edit_failed: %s" % exc)
                if mirror and region["layout"]["style"] == "subtitle":   # stays as drawn after all
                    _paste_unflipped(base, image, region)
    if editor is None:
        for region in placed:
            if is_art_text(region) and (region.get("translation") or {}).get("keep_original"):
                region["edited"], region["edit_method"] = True, "kept-as-drawn"
    shown = [records.mirror_region(r, width) for r in regions] if mirror else regions   # with "edited" flags
    if editor is not None and getattr(stages, "erase_balloons", None) is not None:
        out = stages.render_page(base, shown, erase=False)
    else:
        out = stages.render_page(base, shown)
    notes = [(r, s) for r, s in zip(regions, shown) if (r.get("translation") or {}).get("keep_original")
             and not r.get("as_drawn") and r["translation"]["text"] != r["source_text"]]   # else it says nothing
    if notes:
        out = draw_footnotes(out, notes, pack)
    return out


def _failed(page, exc):
    page["status"] = "failed"
    page["warnings"].append("error: %s: %s" % (type(exc).__name__, str(exc)[:300]))


def recognise_page(ctx, stages, number, name, image, raw, source_language, target_code, notebook):
    """Detection and recognition of one page (always on the original page). The characters it shows
    wait in ``page["characters"]`` for ``translate_page``. A failure marks the page ``failed``."""
    page = records.new_page(number, name, raw, image.width, image.height)
    page["versions"] = {"detect": stages.DETECT_VERSION, "typeset": stages.TYPESET_VERSION,
                        "recognition": comic_model.RECOGNITION_VERSION,
                        "translation": comic_model.TRANSLATION_VERSION, "shorten": comic_model.SHORTEN_VERSION}
    if ctx.stopped:
        page["status"] = "failed"
        page["warnings"].append("error: skipped, %s" % ctx.stopped)
        return page
    base_deps = _base_deps(page, stages, source_language, target_code)
    try:
        candidates = []
        for i, candidate in enumerate(stages.detect_candidates(image)):
            try:
                records.validate_candidate(candidate, "candidate", image.width, image.height)
                candidates.append(candidate)
            except records.ComicRecordError:
                page["warnings"].append("invalid_candidate:%d" % (i + 1))
        prompt = comic_model.recognition_prompt(image, candidates, source_language, notebook, ctx.right_to_left)
        parsed = ctx.call(
            RECOGNITION_STAGE, prompt, lambda result: comic_model.parse_recognition(result.text, len(candidates)),
            dict(base_deps, stage=comic_model.RECOGNITION_VERSION, marks=len(candidates)),
            _cap(8192, len(candidates), 400), role=ctx.recognizer_role)
        page["regions"] = comic_model.reconcile(page, image, candidates, parsed, stages.snap_region)
        if ctx.placement_check and page["regions"]:
            check_placement(ctx, stages, page, image, base_deps)
        apply_kinds(page["regions"])
        measure_balloons(stages, page, image)
        resolve_shared_words(page["regions"])
        separate_regions(page["regions"])
        make_room(page["regions"])
        page["summary"] = parsed["summary"]
        page["panels"] = parsed.get("panels", [])
        page["status"] = "recognised"
        page["characters"] = [{"name": c["name"], "target_name": "", "gender": c["gender"],
                               "note": c["appearance"]} for c in parsed["characters"]]
        return page
    except _FATAL:
        raise
    except Exception as exc:
        _failed(page, exc)
        return page


def _dialogue(page):
    """The page's lines as the next page's translator sees them (after the review)."""
    return [{"speaker": r["speaker"], "source": r["source_text"], "target": r["translation"]["text"]}
            for r in page["regions"] if r["translation"] and not r.get("as_drawn")]


def translate_page(ctx, stages, page, image, source_language, target_code, notebook, summaries, dialogue=None):
    """Translation of a recognised page; its summary feeds the next page's translation. Returns
    the page; a failure marks it ``failed``."""
    if page["status"] == "failed":
        return page
    pack = target_languages.load(target_code)
    base_deps = _base_deps(page, stages, source_language, target_code)
    try:
        _merge(notebook, dict(records.new_notebook(), characters=page.pop("characters")), page)
        if not page["regions"]:
            page["warnings"].append("no_text")
            return page
        font = stages.font_for(target_code)
        for region in page["regions"]:
            region["capacity"] = max(1, int(stages.capacity(region, font, pack.rtl, image.height)))
        leave_wordless(page["regions"])
        worded = [r for r in page["regions"] if not r.get("as_drawn")]
        if not worded:
            page["status"] = "translated"
            summaries.append(page["summary"])
            return page
        answer = _translate(ctx, image, page, worded, notebook, summaries, source_language, target_code,
                            dialogue, base_deps)
        for item, region in zip(answer["translations"], worded):
            region["translation"] = {"text": item["text"], "status": "ok", "note": item["note"]}
            if region["kind"] == "sign":      # scene lettering stays in the original
                region["translation"]["keep_original"] = True
                if item.get("footnote"):
                    region["translation"]["footnote"] = True
        _merge(notebook, answer["notebook"], page)
        page["summary"] = answer["summary"] or page["summary"]
        page["status"] = "translated"
        summaries.append(page["summary"])
        return page
    except _FATAL:
        raise
    except Exception as exc:
        _failed(page, exc)
        return page


def _base_deps(page, stages, source_language, target_code):
    return {"page": page["index"], "image": page["image_sha256"], "detect": stages.DETECT_VERSION,
            "source": source_language, "target": target_code}


def _merge(notebook, update, page):
    merged, warnings = comic_model.merge_notebook(notebook, update)
    notebook.clear()
    notebook.update(merged)
    page["warnings"].extend(w for w in warnings if w not in page["warnings"])


def _translate(ctx, image, page, regions, notebook, summaries, source_language, target_code, dialogue, base_deps):
    ids = [r["region_id"] for r in regions]
    kinds = {r["region_id"]: r["kind"] for r in regions}
    sources = {r["region_id"]: r["source_text"] for r in regions}
    # A mismeasured balloon must not make the translator drop the meaning: the hint never asks
    # for less than the source needs (Japanese says it in far fewer characters).
    need = 2 if source_language in comic_model.RIGHT_TO_LEFT_SOURCES else 0.8
    capacities = {r["region_id"]: max(r.get("capacity", 0), int(need * len(r["source_text"]))) for r in regions}
    view = dict(page, regions=regions)
    prompt = comic_model.translation_prompt(image, view, notebook, summaries, source_language, target_code,
                                            capacities, dialogue)
    deps = dict(base_deps, stage=comic_model.TRANSLATION_VERSION, regions=ids)
    if len(regions) != len(page["regions"]):   # a retranslation after a fresh reading of the source
        deps["sources"] = sources
    return ctx.call(TRANSLATION_STAGE, prompt,
                    lambda result: comic_model.parse_translation(result.text, ids, target_code, kinds, sources),
                    deps, _cap(6144, len(ids), 400))


def review_group(ctx, stages, group, images, notebook, source_language, target_code):
    """The literary review mechanism over ``group`` (translated pages), unit by unit."""
    for unit in comic_review.units(group, ctx.review_unit):
        try:
            _review_unit(ctx, stages, unit, images, notebook, source_language, target_code)
        except _FATAL:
            raise
        except (chapter_pipeline.ChapterPipelineError, comic_model.ComicModelError, TranslationBudgetError) as exc:
            for page, _ in unit:
                if "review_failed" not in page["warnings"]:
                    page["warnings"].append("review_failed")
            if isinstance(exc, TranslationBudgetError):
                return


def _unit_deps(unit, stages, source_language, target_code, stage):
    return {"stage": stage, "detect": stages.DETECT_VERSION, "source": source_language, "target": target_code,
            "images": [page["image_sha256"] for page, _ in unit],
            "regions": {comic_review.label(r): [r["source_text"], r["translation"]["text"]]
                        for _, regions in unit for r in regions}}


def _review_unit(ctx, stages, unit, images, notebook, source_language, target_code):
    by_label = {comic_review.label(r): (page, r) for page, regions in unit for r in regions}
    labels = list(by_label)
    issues = ctx.call(
        REVIEW_STAGE, comic_review.critic_prompt(unit, images, notebook, source_language, target_code),
        lambda result: comic_review.parse_critique(result.text, labels),
        _unit_deps(unit, stages, source_language, target_code, comic_review.CRITIC_VERSION),
        _cap(6144, len(labels), 300), role=ctx.review_role)
    for page, _ in unit:
        page["reviewed"] = page.get("reviewed", 0) + sum(1 for i in issues if by_label[i["id"]][0] is page)
    rereads, changed = {}, set()
    for issue in issues:
        page, region = by_label[issue["id"]]
        record = region["translation"].setdefault("review", {"issues": [], "applied": [], "notes": []})
        record["issues"].append(issue)
        if issue["category"] == comic_review.SOURCE_READING:
            rereads.setdefault(issue["id"], issue)

    def apply(findings):
        changed.update(_apply_issues(ctx, stages, unit, images, by_label, findings, notebook, source_language,
                                     target_code))
    apply([i for i in issues if i["id"] not in rereads])
    if rereads:
        reread = _reread(ctx, stages, unit, images, by_label, rereads, notebook, source_language, target_code)
        changed.update(rereads)
        # Findings beside a doubt about the source stand when the reading was confirmed; a new
        # reading was translated afresh, so there they are only recorded.
        others = [i for i in issues if i["id"] in rereads and i["category"] != comic_review.SOURCE_READING]
        for issue in others:
            if issue["id"] in reread:
                by_label[issue["id"]][1]["translation"]["review"]["notes"].append(issue)
        apply([i for i in others if i["id"] not in reread])
    if changed and ctx.recheck:
        focus = sorted(changed)
        notes = ctx.call(
            REVIEW_STAGE,
            comic_review.critic_prompt(unit, images, notebook, source_language, target_code, focus=set(focus)),
            lambda result: comic_review.parse_critique(result.text, focus),
            dict(_unit_deps(unit, stages, source_language, target_code, comic_review.CRITIC_VERSION),
                 recheck=focus), _cap(4096, len(focus), 300), role=ctx.review_role)
        for issue in notes:   # each finding is sent once: recheck findings are recorded, not applied
            by_label[issue["id"]][1]["translation"]["review"].setdefault("recheck", []).append(issue)


def _apply_issues(ctx, stages, unit, images, by_label, issues, notebook, source_language, target_code):
    """Apply review findings in place, or by one correction call for those whose span is not found;
    a mere suggestion is noted. Returns the labels of the changed regions."""
    pending, changed = {}, set()
    for issue in issues:
        name = issue["id"]
        region = by_label[name][1]
        translation, record = region["translation"], region["translation"]["review"]
        if not comic_review.applies(issue):
            record["notes"].append(issue)
            continue
        replaced = comic_review.apply_span(translation["text"], issue)
        if replaced is not None:
            try:
                comic_model._check_script(replaced, target_code, name)
            except comic_model.ComicModelError:
                replaced = None
        if replaced is None:
            pending.setdefault(name, []).append(issue)
            continue
        record.setdefault("previous", translation["text"])
        translation["text"] = replaced
        record["applied"].append(dict(issue, method="span"))
        changed.add(name)
    if pending:
        kinds = {name: r["kind"] for name, (_, r) in by_label.items()}
        sources = {name: by_label[name][1]["source_text"] for name in pending}
        fixed = ctx.call(
            CORRECTION_STAGE,
            comic_review.correction_prompt(unit, images, pending, notebook, source_language, target_code),
            lambda result: comic_review.parse_correction(result.text, list(pending), target_code, kinds, sources),
            dict(_unit_deps(unit, stages, source_language, target_code, comic_review.CORRECTION_VERSION),
                 pending={name: [i["suggested_correction"] for i in items] for name, items in pending.items()}),
            _cap(4096, len(pending), 400))
        for name, text in fixed.items():
            translation = by_label[name][1]["translation"]
            record = translation["review"]
            record.setdefault("previous", translation["text"])
            translation["text"] = text
            record["applied"].extend(dict(issue, method="correction") for issue in pending[name])
            changed.add(name)
    return changed


def _reread(ctx, stages, unit, images, by_label, rereads, notebook, source_language, target_code):
    """Fresh reading of doubted lettering, then a retranslation of the regions whose reading
    changed (recorded on the region; the earlier transcription is kept). Returns their labels."""
    names = sorted(rereads)
    items = [by_label[name] for name in names]
    readings = ctx.call(
        REREAD_STAGE, comic_review.reread_prompt(items, images, rereads, source_language),
        lambda result: comic_review.parse_reread(result.text, names),
        dict(_unit_deps(unit, stages, source_language, target_code, comic_review.REREAD_VERSION), reread=names),
        _cap(2048, len(names), 300), role=ctx.recognizer_role)
    by_page = {}
    for name in names:
        page, region = by_label[name]
        if readings[name] != region["source_text"]:
            region["source_reread"] = {"previous": region["source_text"], "reviewer": rereads[name]["source_span"]}
            region["source_text"] = readings[name]
            by_page.setdefault(page["index"], (page, []))[1].append(region)
    for page, regions in by_page.values():
        answer = _translate(ctx, images[page["index"]], page, regions, notebook, [], source_language, target_code,
                            None, _base_deps(page, stages, source_language, target_code))
        for item, region in zip(answer["translations"], regions):
            record = region["translation"]["review"]
            record.setdefault("previous", region["translation"]["text"])
            region["translation"]["text"] = item["text"]
            record["applied"].append(dict(rereads[comic_review.label(region)], method="reread"))
    return {comic_review.label(region) for _, regions in by_page.values() for region in regions}


def _locator(ctx, page):
    """Sign locator for the editor's fallback: a journaled vision call returning the lettering's
    quadrilateral on the editor's crop (a failure becomes a SignEditError: backing patch)."""
    def locate(image, region, source):
        box, prompt = comic_edit.quad_prompt(image, region, source)
        try:
            return ctx.call(LOCATE_STAGE, prompt, lambda result: _quad(result.text),
                            {"stage": "comic-sign-locate@1", "page": page["index"], "image": page["image_sha256"],
                             "region": region["region_id"], "box": list(box), "source": source}, 2048,
                            role=ctx.recognizer_role)
        except _FATAL:
            raise
        except (chapter_pipeline.ChapterPipelineError, comic_model.ComicModelError, TranslationBudgetError) as exc:
            raise comic_edit.SignEditError("the sign could not be located (%s)" % type(exc).__name__) from None
    return locate


def _quad(text):
    try:
        return comic_edit.parse_quad(text)
    except comic_edit.SignEditError as exc:
        raise comic_model.ComicModelError(str(exc)) from None


SHORTEN_LEAST = 0.6      # a shortened translation keeps at least this share of its characters
PROSE_PAGE_CHARS = 800   # narration on a page beyond this: a text page, not a comic page


def is_comic_page(page):
    """A page of panels to be read right to left: at least two panels or any balloon or sound
    effect, and not mostly prose. Cover, title, credits and text pages are not mirrored."""
    regions = page.get("regions") or []
    prose = sum(len(r["source_text"]) for r in regions if r["kind"] == "narration")
    if prose >= PROSE_PAGE_CHARS:
        return False
    return len(page.get("panels") or []) >= 2 or any(r["kind"] in ("speech", "thought", "sfx") for r in regions)


def finish_page(ctx, stages, page, image, source_language, target_code, mirror=False):
    """Typesetting (at most one shorten call) and rendering; returns the output image (the
    original, unmirrored, for a failed page)."""
    if page["status"] == "failed":
        return image
    mirror = mirror and is_comic_page(page)     # cover, title, credits and prose pages keep their layout
    page["mirrored"] = mirror
    if not page["regions"]:
        page["status"] = "rendered"
        return ImageOps.mirror(image) if mirror else image
    pack = target_languages.load(target_code)
    font = stages.font_for(target_code)
    base_deps = _base_deps(page, stages, source_language, target_code)
    for region in page["regions"]:             # kana or kanji given back untranslated: the font has no such glyph
        text = region["translation"]["text"]
        if text == region["source_text"] and any(ord(ch) >= 0x2E80 for ch in text):
            region["as_drawn"] = region["skip_layout"] = True
    try:
        kinds = {r["region_id"]: r["kind"] for r in page["regions"]}
        sources = {r["region_id"]: r["source_text"] for r in page["regions"]}
        trim = getattr(stages, "trim_to_ink", None)
        if trim is not None:          # text areas end at drawn lines of the page as it will look
            erased = image.copy()
            stages.erase_balloons(erased, page["regions"])
            for region in page["regions"]:
                if region.get("plain_background"):
                    trim(region, erased)
                    trim(region, erased, "room")
        for region in page["regions"]:
            if region.get("skip_layout"):
                region["translation"]["status"] = "skipped"
                continue
            _fit_region(stages, region, font, pack.rtl, image.size, mirror)
        over = [r for r in page["regions"] if r["translation"]["status"] == "overflow"]
        if over:
            # asked for, and accepted, down to a share of the text: shorter than that is not the
            # same line said briefly but another line ("La madre que..." became one letter)
            least = {r["region_id"]: int(SHORTEN_LEAST * len(r["translation"]["text"])) for r in over}
            items = [{"id": r["region_id"], "text": r["translation"]["text"],
                      "max_chars": max(r.get("capacity", 0), least[r["region_id"]])} for r in over]
            over_ids = [i["id"] for i in items]
            current = {i["id"]: i["text"] for i in items}
            try:
                shorter = ctx.call(
                    SHORTEN_STAGE, comic_model.shorten_prompt(image, page, items, target_code),
                    lambda result: comic_model.parse_shorten(result.text, over_ids, target_code, current, kinds,
                                                             sources),
                    dict(base_deps, stage=comic_model.SHORTEN_VERSION, typeset=stages.TYPESET_VERSION,
                         regions=over_ids, current=current), _cap(4096, len(items), 300))
            except _FATAL:
                raise
            except (chapter_pipeline.ChapterPipelineError, comic_model.ComicModelError, TranslationBudgetError):
                page["warnings"].append("shorten_failed")
            else:
                for region in over:
                    if len(shorter[region["region_id"]]) < least[region["region_id"]]:
                        region["warnings"].append("shorten_refused")
                        continue
                    region["translation"]["text"] = shorter[region["region_id"]]
                    _fit_region(stages, region, font, pack.rtl, image.size, mirror)
        clear_captions(page["regions"])
        rendered = _render(stages, image, page["regions"], mirror, ctx.editor, pack, _locator(ctx, page),
                           source_language)
        page["mirrored"] = mirror
        page["status"] = "rendered"
        return rendered
    except _FATAL:
        raise
    except Exception as exc:
        _failed(page, exc)
        return image


# ---------------------------------------------------------------- outputs

def _write_cbz(path, pages_dir, names, language=None, rtl=False):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as archive:
        for name in names:
            archive.write(pages_dir / name, name)
        if rtl:  # comic readers turn pages right to left
            archive.writestr("ComicInfo.xml", '<?xml version="1.0" encoding="utf-8"?>\n<ComicInfo>'
                             '<LanguageISO>%s</LanguageISO><Manga>YesAndRightToLeft</Manga></ComicInfo>\n'
                             % html.escape(language or ""))


def _write_pdf(path, pages_dir, names, batch=8):
    """A few pages at a time: a long comic's rendered pages do not fit in memory together."""
    for start in range(0, len(names), batch):
        with contextlib.ExitStack() as stack:
            first, *rest = [stack.enter_context(Image.open(pages_dir / n)) for n in names[start:start + batch]]
            first.save(path, "PDF", save_all=True, append_images=rest, append=start > 0, resolution=150.0)


def _cell(text, rtl=False):
    return '<td%s>%s</td>' % (' dir="rtl" lang="he"' if rtl else "", html.escape(text or ""))


def render_review(comic, names, rtl, html_lang, mock):
    """Side-by-side review page (relative links, escaped text)."""
    parts = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Comic review</title>'
             '<style>body{font:14px sans-serif;margin:1em 2em}.pair{display:flex;gap:1em;align-items:flex-start}'
             '.pair img{max-width:48%;height:auto;border:1px solid #888}table{border-collapse:collapse;margin:1em 0;'
             'width:100%}td,th{border:1px solid #ccc;padding:.3em .5em;vertical-align:top}.warn{color:#a40}'
             '.failed{color:#b00;font-weight:bold}</style></head><body>',
             "<h1>Comic review: %s to %s</h1>" % (html.escape(comic["source_language"]),
                                                  html.escape(comic["target_language"]))]
    if mock:
        parts.append("<p class=\"warn\">Mock run: the translations are placeholders, not real text.</p>")
    for page, name in zip(comic["pages"], names):
        parts.append('<section><h2>Page %d <small>%s</small></h2>' % (page["index"], html.escape(page["source_name"])))
        if page["status"] == "failed":
            parts.append('<p class="failed">This page failed; the original is shown.</p>')
        parts.append('<div class="pair"><a href="originals/%s"><img src="originals/%s" alt="original"></a>'
                     '<a href="pages/%s"><img src="pages/%s" alt="translated"></a></div>' % ((name,) * 4))
        if page["summary"]:
            parts.append("<p>%s</p>" % html.escape(page["summary"]))
        if page["warnings"]:
            parts.append('<p class="warn">Page warnings: %s</p>' % html.escape("; ".join(page["warnings"])))
        parts.append("<table><tr><th>Order</th><th>Kind</th><th>Speaker</th><th>Source</th><th>Translation</th>"
                     "<th>Warnings</th></tr>")
        for region in page["regions"]:
            translation = region["translation"] or {}
            notes = list(region["warnings"])
            review = translation.get("review") or {}
            for issue in review.get("applied", []):
                notes.append("applied %s/%s (%s): %s" % (issue["category"], issue["severity"], issue["method"],
                                                        issue["problem"]))
            for issue in review.get("notes", []):
                notes.append("note %s/%s: %s" % (issue["category"], issue["severity"], issue["problem"]))
            for issue in review.get("recheck", []):
                notes.append("recheck %s/%s: %s" % (issue["category"], issue["severity"], issue["problem"]))
            if review.get("previous"):
                notes.append("was: %s" % review["previous"])
            if region.get("source_reread"):
                notes.append("source re-read; was: %s" % region["source_reread"]["previous"])
            parts.append("<tr><td>%d</td>%s%s%s%s%s</tr>" % (
                region["order"], _cell(region["kind"]), _cell(region["speaker"]), _cell(region["source_text"]),
                _cell(translation.get("text"), rtl), _cell("; ".join(notes))))
        parts.append("</table></section>")
    parts.append("</body></html>")
    return "\n".join(parts)


def _read_notebook(path):
    if not path or not Path(path).is_file():
        return records.new_notebook()
    try:
        return records.validate_notebook(json.loads(Path(path).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        raise ComicPipelineError("cannot read the notebook %s (%s)" % (path, exc)) from None


def _write_json(path, data):
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- run

def _settle_budget(store, comic_id, budget_usd):
    """A task's budget is fixed by its first call. A higher ``--budget-usd`` on a later run is
    the user raising the ceiling (recorded as a user decision); a lower one keeps the stored
    ceiling, which is returned."""
    try:
        stored = store.status(comic_id)["hard_list_usd"]
    except RuntimeControlsError:
        return budget_usd                      # no call yet: the first call fixes the policy
    if budget_usd > stored:
        store.user_raise_limits(comic_id, hard_list_usd=budget_usd)
        return budget_usd
    return stored


def _settled_cap(store, comic_id, shared_cap):
    """The task's shared output limit is fixed by its first call too: a rerun with another model
    keeps the stored one and its calls stay within it.
    shortcut: after a mock run the limit is the mock's 16384; a longer answer needs a new folder."""
    try:
        return store._task(comic_id)["output_cap"]
    except RuntimeControlsError:
        return shared_cap                      # no call yet


def comic_id_for(input_path, source_language, target_code):
    return "comic-" + hashlib.sha256(
        ("%s|%s|%s" % (Path(input_path).name, source_language, target_code)).encode("utf-8")).hexdigest()[:12]


def saved_page(out, index, image_sha256=None):
    """The record of a page an incremental run finished, or None: ``{"page", "notebook", "seen"}``."""
    try:
        record = json.loads((Path(out) / ".state" / "pages" / ("%03d.json" % index)).read_text(encoding="utf-8"))
        records.validate_page(record["page"])
        records.validate_notebook(record["notebook"])
        records.validate_notebook(record["seen"])
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if image_sha256 is not None and record["page"]["image_sha256"] != image_sha256:
        return None
    return record if (Path(out) / "pages" / ("%03d.png" % index)).is_file() else None


def run_comic(input_path, out_dir, source_language, target_code, model="mock", model_config=None, budget_usd=1.0,
              pages=None, notebook_path=None, adapter_factory=None, stages=None, progress=None, sleep=None,
              mirror="auto", review=True, configuration=None, review_unit="page", recheck=True,
              edit_art_text=False, edit_budget_usd=1.0, edit_quality="medium", edit_client=None,
              placement_check=False, incremental=False, stop=None, right_to_left=None):
    """Translate a comic into ``out_dir`` and return the validated comic dict.

    ``incremental`` (the application): every finished page is saved with the notebook as it stood
    and is not made again by a later run; the next page is read while the current one is translated;
    the work ends when the budget does; PDF, CBZ and review page are left to the caller.
    ``stop(pages so far)`` is asked before each page: true ends the run there.
    ``right_to_left`` is the comic's reading direction when its language does not tell it."""
    if model not in ("mock", "configured"):
        raise ComicPipelineError("model must be mock or configured")
    try:
        target_languages.load(target_code)
    except target_languages.TargetLanguageError as exc:
        raise ComicPipelineError(str(exc)) from None
    pack = target_languages.load(target_code)
    mirror = should_mirror(mirror, source_language, target_code, right_to_left)
    out = Path(out_dir)
    stages = stages or default_stages()
    sleep = sleep or time.sleep
    mock_adapter = None
    if model == "mock":
        configuration = ModelConfiguration.from_dict(MOCK_CONFIG)
        if adapter_factory is None:
            adapter_factory, mock_adapter = _mock_adapter_factory()
    else:
        if configuration is None:
            if not model_config:
                raise ComicPipelineError("--model configured needs --model-config PATH or --translator")
            configuration = load_model_configuration(model_config)
        configuration.resolve(ROLE)
        adapter_factory = adapter_factory or _configured_adapter_factory()
    notebook = _read_notebook(notebook_path)
    for sub in ("pages", "originals", ".state", ".state/pages"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    selected = parse_pages(pages)
    comic_id = comic_id_for(input_path, source_language, target_code)
    comic = records.new_comic(comic_id, source_language, target_code)
    names = []
    store = ControlStore(validate_store_path(out / ".state" / "controls.sqlite3"), create=True)
    try:
        with contextlib.ExitStack() as stack, WorkJournal(out / ".state" / "journal.sqlite3", create=True) as journal:
            sources = open_input(input_path, stack)
            if not sources:
                raise ComicPipelineError("the input holds no images")
            if selected is not None:
                selected = parse_pages(pages, len(sources))
            todo = [(i + 1, s) for i, s in enumerate(sources) if selected is None or (i + 1) in selected]
            budget_usd = _settle_budget(store, comic_id, budget_usd)
            ctx = _Context(comic_id, configuration, store, journal, budget_usd, adapter_factory, sleep, review,
                           review_unit, recheck)
            ctx.shared_cap = _settled_cap(store, comic_id, ctx.shared_cap)
            ctx.placement_check = placement_check
            ctx.right_to_left = right_to_left
            if edit_art_text:
                ctx.editor = comic_edit.SignEditor(out / ".state", edit_client or _openai_image_client(),
                                                   edit_budget_usd, edit_quality)
            summaries, dialogue = [], []
            group_size = comic_review.parse_scope(review_unit)[1] if review else 1
            results, group = [], []

            def done(page, file_name):
                results.append((page, file_name))
                if progress:
                    progress(len(results), len(todo), page["page_id"])

            def flush():
                if review and group:
                    review_group(ctx, stages, [page for page, _, _ in group], {page["index"]: image
                                 for page, image, _ in group}, notebook, source_language, target_code)
                for page, image, seen in group:
                    rendered = finish_page(ctx, stages, page, image, source_language, target_code, mirror)
                    file_name = "%03d.png" % page["index"]
                    image.save(out / "originals" / file_name)
                    rendered.save(out / "pages" / file_name)
                    if incremental and page["status"] == "rendered":
                        _write_json(out / ".state" / "pages" / ("%03d.json" % page["index"]),
                                    {"page": page, "notebook": notebook, "seen": seen})
                    done(page, file_name)
                if group:
                    dialogue[:] = _dialogue(group[-1][0])
                group.clear()

            loaded = {}

            def load(position):
                """``(image, bytes, saved record)`` of a page, or the reason it cannot be read."""
                if position not in loaded:
                    number, (_, read) = todo[position]
                    try:
                        image, raw = read()
                        loaded[position] = (image, raw, saved_page(out, number, records.image_sha256(raw))
                                            if incremental else None)
                    except ComicPipelineError as exc:
                        loaded[position] = exc
                return loaded[position]

            def recognise(context, position, image, raw, known):
                number, (name, _) = todo[position]
                return recognise_page(context, stages, number, name, image, raw, source_language, target_code, known)

            def read_ahead(*arguments):
                with ctx.reading_ahead() as context:
                    return recognise(context, *arguments), context

            if incremental:
                ctx.recover_lost()      # of a run that was killed: no other call is under way yet
                if not journal.count(comic_id, "unknown", "dispatched"):
                    ctx.stages = (READING_STAGES, False)

            reader = stack.enter_context(ThreadPoolExecutor(1, thread_name_prefix="comic-reader"))
            ahead, known = None, copy.deepcopy(notebook)
            for position, (number, (name, _)) in enumerate(todo):
                if (stop and stop([page for page, _ in results])) or (incremental and ctx.stopped):
                    break
                source = load(position)
                loaded.pop(position)
                if isinstance(source, ComicPipelineError):
                    flush()
                    page = records.new_page(number, name, b"unreadable", 1, 1)
                    page["status"] = "failed"
                    page["warnings"].append("error: %s" % source)
                    results.append((page, None))
                    continue
                image, raw, record = source
                if record:
                    flush()
                    page = record["page"]
                    # what earlier pages have added since (a page that failed then) is kept
                    merged, _ = comic_model.merge_notebook(record["notebook"], dict(notebook, story=""))
                    notebook.clear()
                    notebook.update(merged)
                    known = record["seen"]
                    summaries.append(page["summary"])
                    dialogue[:] = _dialogue(page)
                    done(page, "%03d.png" % number)
                    continue
                if ahead is not None:
                    (page, context), ahead = ahead.result(), None
                    ctx.recognizer_role = context.recognizer_role
                    ctx.stopped = ctx.stopped or context.stopped
                    if ctx.stopped:
                        break
                else:
                    page = recognise(ctx, position, image, raw, known if incremental else notebook)
                seen, _ = comic_model.merge_notebook(notebook, {"characters": page.get("characters", [])})
                if ctx.stages and position + 1 < len(todo) and not (stop and stop([p for p, _ in results])):
                    following = load(position + 1)
                    if not isinstance(following, ComicPipelineError) and not following[2]:
                        ahead = reader.submit(read_ahead, position + 1, following[0], following[1], seen)
                known = seen
                page = translate_page(ctx, stages, page, image, source_language, target_code, notebook, summaries,
                                      dialogue)
                group.append((page, image, seen))
                if len(group) >= group_size:
                    flush()
            flush()
            for page, file_name in results:
                comic["pages"].append(page)
                names.append(file_name)
            comic["notebook"] = notebook
            if ctx.stopped:
                comic["stopped"] = ctx.stopped
            records.validate_comic(comic)
    finally:
        store.close()
    if incremental:
        return comic
    good = [n for n in names if n]
    if good:
        _write_cbz(out / "comic.cbz", out / "pages", good, target_code, pack.rtl)
        _write_pdf(out / "comic.pdf", out / "pages", good)
    _write_json(out / "comic.json", comic)
    reviewed = [p for p, n in zip(comic["pages"], names) if n]
    review_comic = dict(comic, pages=reviewed)
    (out / "review.html").write_text(
        render_review(review_comic, good, pack.rtl, pack.html_lang, model == "mock"),
        encoding="utf-8")
    if notebook_path:
        _write_json(Path(notebook_path), notebook)
    return comic


# ---------------------------------------------------------------- CLI

def _safe_print(text):
    encoding = getattr(sys.stdout, "encoding", None) or "ascii"
    print(text.encode(encoding, "replace").decode(encoding))


def summarize(comic, out_dir):
    pages = comic["pages"]
    counts = {}
    for page in pages:
        counts[page["status"]] = counts.get(page["status"], 0) + 1
    overflow = sum(1 for p in pages for r in p["regions"] if "overflow" in r["warnings"])
    lines = ["pages: %d (%s)" % (len(pages), ", ".join("%s %d" % item for item in sorted(counts.items()))),
             "regions: %d, overflow: %d" % (sum(len(p["regions"]) for p in pages), overflow),
             "output: %s" % out_dir]
    for page in pages:
        if page["status"] == "failed":
            lines.append("page %d failed: %s" % (page["index"], "; ".join(w for w in page["warnings"]
                                                                             if w.startswith("error"))))
    return "\n".join(lines)


def _openai_image_client():
    """OpenAI client for image edits; the key comes from OPENAI_API_KEY or the saved key store."""
    import openai
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        from ..models.key_store import default_key_store
        store = default_key_store()
        key = (store.load_all() if store is not None else {}).get("openai")
    if not key:
        raise ComicPipelineError("sign editing needs an OpenAI key (OPENAI_API_KEY or the saved key)")
    return openai.OpenAI(api_key=key, max_retries=0, timeout=comic_edit.EDIT_TIMEOUT_SECONDS)


def _catalogue_selection(spec):
    parts = (spec or "").split(":")
    if len(parts) not in (2, 3) or not all(parts):
        raise ComicPipelineError("model spec must be PROVIDER:MODEL[:REASONING], got %r" % spec)
    selection = {"source": "catalog", "provider": parts[0], "model": parts[1]}
    if len(parts) == 3:
        selection["reasoning"] = parts[2]
    return selection


def catalogue_configuration(translator, reviewer=None, recognizer=None):
    """Model configuration from catalogue specs, built the way the web UI builds it (keys come
    from the provider's environment variable or the saved key store). ``recognizer`` adds the
    comic_recognizer role (reading the page) with its own model."""
    from ..models.settings import ModelSettingsError, build_configuration
    roles = {"translator": _catalogue_selection(translator)}
    if reviewer:
        roles["semantic_reviewer"] = _catalogue_selection(reviewer)
    try:
        configuration = build_configuration(roles)
        if not recognizer:
            return configuration
        reading = build_configuration({"translator": _catalogue_selection(recognizer)}).to_dict()
        merged = configuration.to_dict()
        model = reading["models"]["translator"]
        provider_id = model["provider"]
        if provider_id in merged["providers"] and merged["providers"][provider_id] != reading["providers"][provider_id]:
            provider_id += "-recognizer"
        merged["providers"][provider_id] = reading["providers"][model["provider"]]
        merged["models"][RECOGNIZER_ROLE] = dict(model, provider=provider_id)
        return ModelConfiguration.from_dict(merged)
    except ModelSettingsError as exc:
        raise ComicPipelineError(str(exc)) from None


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m scholarly_translation.comics.pipeline",
                                     description="Translate comic pages in place.")
    parser.add_argument("input", help="image, folder of images, .cbz/.zip or .pdf")
    parser.add_argument("--out", required=True, help="output folder")
    parser.add_argument("--source-language", required=True, choices=sorted(comic_model.LANGUAGE_NAMES))
    parser.add_argument("--target", required=True, help="target language code (he)")
    parser.add_argument("--model", choices=("mock", "configured"), default="mock")
    parser.add_argument("--model-config", help="model configuration JSON (for --model configured)")
    parser.add_argument("--budget-usd", type=float, default=1.0)
    parser.add_argument("--pages", help="pages to process, e.g. 1-5,8")
    parser.add_argument("--notebook", help="comic notebook JSON shared across volumes (read, then written)")
    parser.add_argument("--translator", help="catalogue model for recognition and translation, "
                                             "PROVIDER:MODEL[:REASONING], e.g. openai:gpt-6.1-sol:high")
    parser.add_argument("--reviewer", help="catalogue model for the review pass (default: the translator)")
    parser.add_argument("--recognizer", help="catalogue model for reading the page (recognition, re-reading, "
                                             "placement; default: the translator)")
    parser.add_argument("--placement-check", choices=("on", "off"), default="off",
                        help="one vision call per page verifying that each region's box holds its lettering")
    parser.add_argument("--review", choices=("on", "off"), default="on",
                        help="independent review (literary mechanism) whose findings are applied automatically")
    parser.add_argument("--review-unit", default="page",
                        help="how much one review call covers: panel, page or pages:N (default page)")
    parser.add_argument("--recheck", choices=("on", "off"), default="on",
                        help="focused recheck of corrected regions (findings recorded, not applied)")
    parser.add_argument("--edit-art-text", "--edit-signs", dest="edit_art_text", choices=("on", "off"),
                        default="off", help="re-letter text in the artwork (sound effects, signs, labels, text on "
                                            "art) in place with an image model (paid, cached)")
    parser.add_argument("--edit-budget-usd", type=float, default=1.0, help="ceiling for sign edits")
    parser.add_argument("--edit-quality", choices=("low", "medium", "high"), default="medium")
    parser.add_argument("--mirror", choices=("auto", "yes", "no"), default="auto",
                        help="mirror pages so the panels read right to left (auto: LTR comic into an RTL language)")
    args = parser.parse_args(argv)
    try:
        configuration = None
        if args.translator:
            configuration = catalogue_configuration(args.translator, args.reviewer, args.recognizer)
            args.model = "configured"
        comic = run_comic(args.input, args.out, args.source_language, args.target, args.model, args.model_config,
                          args.budget_usd, args.pages, args.notebook, mirror=args.mirror,
                          review=args.review == "on", configuration=configuration, review_unit=args.review_unit,
                          recheck=args.recheck == "on", edit_art_text=args.edit_art_text == "on",
                          placement_check=args.placement_check == "on",
                          edit_budget_usd=args.edit_budget_usd, edit_quality=args.edit_quality,
                          progress=lambda done, total, page_id: _safe_print("%s done (%d/%d)" % (page_id, done, total)))
    except (ComicPipelineError, ModelConfigError, OpenAIConfigurationError, RuntimeControlsError) as exc:
        _safe_print("error: %s" % exc)
        return 2
    _safe_print(summarize(comic, args.out))
    return 1 if any(p["status"] == "failed" for p in comic["pages"]) else 0


if __name__ == "__main__":
    sys.exit(main())
