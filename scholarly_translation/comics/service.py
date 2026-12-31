"""Comics of the application's comics screen (audit/contracts/comics_screen.md): upload, start,
pause, go on, page view and download. One comic is translated at a time and the others wait in line
(status "waiting"; in memory only, like the keys); the work itself is
``pipeline.run_comic(incremental=True)``. A comic's folder: ``job.json``, ``source.<ext>`` and
``work/`` (what the pipeline writes). Keys never reach it."""
from __future__ import annotations

import contextlib
import json
import math
import re
import secrets
import shutil
import threading
import time
from pathlib import Path

from . import model as comic_model, pipeline
from ..budget.runtime_controls import ControlStore, RuntimeControlsError

MAX_COMIC_BYTES = 500 * 1024 * 1024
SUFFIXES = (".cbz", ".zip", ".pdf", *pipeline.IMAGE_SUFFIXES)
TARGET = "he"
SOL = "gpt-6.1-sol"
# One page as the saved runs measured it, (input, output) tokens, with a margin for repeated calls.
READING_TOKENS, PLACEMENT_TOKENS, SOL_READING_TOKENS = (3700, 5200), (2500, 1500), (3200, 2600)
WRITING_TOKENS, REPEATS = (14000, 5500), 1.3
_ID = re.compile(r"[0-9a-f]{16}")


class ComicServiceError(Exception):
    """``code`` names the reason; the screen has its words."""

    def __init__(self, code):
        super().__init__(code)
        self.code = code


def require(condition, code):
    if not condition:
        raise ComicServiceError(code)


def page_estimates():
    """``{model: {"own": usd, "sol": usd}}``: the list price of a page, by who reads it."""
    from ..learning.controls import learning_model_options
    rates = {entry["model"]: entry["rates_per_million"] for entry in learning_model_options()}

    def usd(model, *parts):
        return REPEATS * sum(i * rates[model]["input"] + o * rates[model]["output"] for i, o in parts) / 1e6
    return {model: {"own": round(usd(model, READING_TOKENS, PLACEMENT_TOKENS, WRITING_TOKENS), 4),
                    "sol": round(usd(model, WRITING_TOKENS) + usd(SOL, SOL_READING_TOKENS), 4)} for model in rates}


def build_configuration(model, reading):
    """The model translates and reviews; it also reads the page, or Sol does."""
    from ..learning.controls import learning_model_options
    providers = {entry["model"]: entry["provider"] for entry in learning_model_options()}
    require(model in providers and reading in ("own", "sol"), "invalid_model")
    return pipeline.catalogue_configuration("%s:%s" % (providers[model], model),
                                            recognizer="openai:" + SOL if reading == "sol" else None)


class ComicJobs:
    def __init__(self, root):
        self.root = Path(root)
        self._lock = threading.RLock()
        self._running = {}              # job id -> pause event
        self._waiting = {}              # job id -> (configuration, adapter factory), the next one first
        self._jobs = {}
        for path in sorted(self.root.glob("*/job.json")):
            try:
                job = json.loads(path.read_text(encoding="utf-8"))
                if _ID.fullmatch(path.parent.name) and job["id"] == path.parent.name:
                    self._jobs[job["id"]] = job
            except (OSError, ValueError, KeyError, TypeError):
                continue                # a damaged record hides one comic, not the screen
        for job in self._jobs.values():
            if job["status"] in ("running", "waiting"):      # the program was closed meanwhile
                self._update(job, status="paused", reason="closed")

    # ---- records
    def _update(self, job, **fields):
        with self._lock:
            job.update(fields)
            if job["id"] in self._jobs:
                pipeline._write_json(self.root / job["id"] / "job.json", job)

    def _job(self, job_id):
        job = self._jobs.get(job_id) if isinstance(job_id, str) else None
        require(job is not None, "not_found")
        return job

    def _work(self, job):
        return self.root / job["id"] / "work"

    def _source(self, job):
        return self.root / job["id"] / job["file"]

    def _finished(self, job):
        """Numbers of the pages an incremental run saved."""
        work = self._work(job)
        return [int(p.stem) for p in sorted((work / ".state" / "pages").glob("*.json"), key=lambda p: int(p.stem))
                if (work / "pages" / (p.stem + ".png")).is_file()]

    def _selected(self, job):
        return sorted(pipeline.parse_pages(job["pages"], job["page_count"]) or range(1, job["page_count"] + 1))

    def _spent(self, job):
        path = self._work(job) / ".state" / "controls.sqlite3"
        if not job["source_language"] or not path.is_file():
            return 0.0
        try:
            with ControlStore(path, create=False) as store:
                status = store.status(pipeline.comic_id_for(self._source(job), job["source_language"], TARGET))
        except RuntimeControlsError:
            return 0.0                   # no call yet
        return status["list_estimated_spent_usd"] + status["held_usd"]

    def view(self, job):
        done = self._finished(job)
        selected = self._selected(job)
        return dict({key: job[key] for key in ("id", "title", "page_count", "source_language", "pages", "model",
                                               "reading", "budget_usd", "status", "reason", "failed")},
                    selected=selected, done=done, spent_usd=round(self._spent(job), 4),
                    queue_position=list(self._waiting).index(job["id"]) + 1 if job["id"] in self._waiting else None,
                    stopping=job["status"] == "running" and self._running[job["id"]].is_set())

    def state(self):
        with self._lock:
            jobs = sorted(self._jobs.values(), key=lambda job: job["created_at"], reverse=True)
            return {"comics": [self.view(job) for job in jobs], "estimates": page_estimates()}

    # ---- actions
    def add(self, name, stream, length):
        """Save an uploaded comic; ``stream`` is read to ``length`` bytes."""
        name = Path(str(name).replace("\\", "/")).name
        suffix = Path(name).suffix.lower()
        require(suffix in SUFFIXES, "unsupported_file")
        require(0 < length <= MAX_COMIC_BYTES, "too_large")
        job_id = secrets.token_hex(8)
        folder = self.root / job_id
        folder.mkdir(parents=True)
        try:
            source = folder / ("source" + suffix)
            with source.open("xb") as handle:
                while length:
                    chunk = stream.read(min(1 << 20, length))
                    if not chunk:
                        raise ConnectionError("incomplete upload")
                    handle.write(chunk)
                    length -= len(chunk)
            try:
                with contextlib.ExitStack() as stack:
                    pages = pipeline.open_input(source, stack)
                    require(pages, "no_pages")
                    pages[0][1]()           # the file really opens
                    count = len(pages)
            except ComicServiceError:
                raise
            except Exception:               # whatever a damaged file makes the readers raise
                raise ComicServiceError("unreadable_file") from None
            job = {"id": job_id, "title": Path(name).stem[:200] or "comic", "file": source.name, "page_count": count,
                   "source_language": None, "pages": "", "model": None, "reading": "own", "budget_usd": None,
                   "status": "new", "reason": None, "failed": {}, "created_at": time.time()}
            with self._lock:
                self._jobs[job_id] = job
                self._update(job)
        except BaseException:
            self._jobs.pop(job_id, None)
            shutil.rmtree(folder, ignore_errors=True)
            raise
        return self.view(job)

    def configuration(self, job_id, model=None, reading=None):
        """The model configuration a start would use; what the first start chose stays."""
        job = self._job(job_id)
        return build_configuration(job["model"] or model, job["reading"] if job["model"] else reading)

    def start(self, job_id, configuration, adapter_factory, *, source_language=None, model=None, reading=None,
              pages="", budget_usd=None, right_to_left=None):
        """First start, going on after a pause, repeating failed pages, or adding pages. The language,
        the reading direction, the model and the reader are those of the first start; the budget may only grow. While another
        comic is translated this one waits in line."""
        with self._lock:
            job = self._job(job_id)
            require(job["status"] not in ("running", "waiting"), "busy")
            language = job["source_language"] or source_language
            require(language in comic_model.LANGUAGE_NAMES, "invalid_language")
            require(right_to_left in (None, True, False), "invalid_direction")
            require(type(budget_usd) in (int, float) and math.isfinite(budget_usd) and budget_usd > 0
                    and budget_usd >= (job["budget_usd"] or 0), "invalid_budget")
            pages = str(pages or "").replace(" ", "")
            try:
                pipeline.parse_pages(pages, job["page_count"])
            except pipeline.ComicPipelineError:
                raise ComicServiceError("invalid_pages") from None
            before = dict(job)
            if job["model"]:
                right_to_left = job.get("right_to_left")        # none in a comic begun before the choice
            try:
                self._update(job, source_language=language, right_to_left=right_to_left, model=job["model"] or model,
                             reading=job["reading"] if job["model"] else reading, pages=pages,
                             budget_usd=budget_usd, status="waiting", reason=None, failed={})
            except BaseException:
                job.update(before)
                raise
            self._waiting[job_id] = configuration, adapter_factory
            self._start_next()
            return self.view(job)

    def _start_next(self):
        with self._lock:
            while self._waiting and not self._running:
                job_id = next(iter(self._waiting))
                configuration, adapter_factory = self._waiting.pop(job_id)
                job, pause = self._jobs[job_id], threading.Event()
                self._running[job_id] = pause
                try:
                    self._update(job, status="running")
                    threading.Thread(target=self._run, args=(job, configuration, adapter_factory, pause),
                                     name="comic", daemon=True).start()
                except (OSError, RuntimeError):     # this one stops; the next in line gets its turn
                    del self._running[job_id]
                    job.update(status="paused", reason="disk")

    def _run(self, job, configuration, adapter_factory, pause):
        fields = {"status": "paused", "reason": "error"}
        failed = {}

        def stop(pages):
            found = {str(p["index"]): _reason(p) for p in pages if p["status"] == "failed"}
            if found != failed:
                failed.update(found)
                self._update(job, failed=dict(failed))
            return pause.is_set()
        try:
            comic = pipeline.run_comic(
                self._source(job), self._work(job), job["source_language"], TARGET, model="configured",
                configuration=configuration, budget_usd=job["budget_usd"], pages=job["pages"],
                adapter_factory=adapter_factory, placement_check=job["reading"] == "own", incremental=True, stop=stop,
                right_to_left=job.get("right_to_left"))
            stop(comic["pages"])
            if comic.get("stopped"):
                failed.clear()           # the page the budget ended on was not tried to its end
                fields = {"status": "paused", "reason": "budget"}
            elif set(self._selected(job)) - set(self._finished(job)) - {int(n) for n in failed}:
                fields = {"status": "paused", "reason": "user"}
            else:
                fields = {"status": "done", "reason": "failed_pages" if failed else None}
        except pipeline._FATAL:
            fields["reason"] = "credentials"
        except OSError:
            fields["reason"] = "disk"
        except Exception:                # shown on the screen as a stop; finished pages stay
            pass
        finally:
            with self._lock:
                del self._running[job["id"]]
                try:
                    self._update(job, failed=dict(failed), **fields)
                finally:
                    self._start_next()

    def pause(self, job_id):
        with self._lock:
            job = self._job(job_id)
            require(job["status"] in ("running", "waiting"), "not_running")
            if self._waiting.pop(job_id, None):
                self._update(job, status="paused", reason="user")
            else:
                self._running[job_id].set()      # takes effect when the current page is finished
            return self.view(job)

    def delete(self, job_id):
        with self._lock:
            job = self._job(job_id)
            require(job["status"] not in ("running", "waiting"), "busy")
            del self._jobs[job_id]
        shutil.rmtree(self.root / job_id, ignore_errors=True)
        return {"deleted": job_id}

    # ---- reading and downloading
    def page(self, job_id, number):
        """The texts of a finished page and the marks a person should look at."""
        job = self._job(job_id)
        require(type(number) is int and number in self._finished(job), "not_found")
        record = pipeline.saved_page(self._work(job), number)
        require(record is not None, "not_found")
        page = record["page"]
        return {"number": number, "texts": [{
            "source": region["source_text"], "target": (region["translation"] or {}).get("text", ""),
            "speaker": region["speaker"], "kind": region["kind"], "as_drawn": bool(region.get("as_drawn")),
            "overflow": "overflow" in region["warnings"]} for region in
            sorted(page["regions"], key=lambda region: region["order"])]}

    def image(self, job_id, number, original=False):
        job = self._job(job_id)
        require(type(number) is int and number in self._finished(job), "not_found")
        return self._work(job) / ("originals" if original else "pages") / ("%03d.png" % number)

    def download(self, job_id, kind):
        """``(path, file name, media type)`` of the finished pages as one file; a page that failed
        is in its place as in the source."""
        require(kind in ("pdf", "cbz"), "invalid_format")
        job = self._job(job_id)
        finished, folder = self._finished(job), self._work(job)
        require(finished, "no_finished_pages")
        names = ["%03d.png" % n for n in sorted({*finished, *map(int, job["failed"])})]
        names = [name for name in names if (folder / "pages" / name).is_file()]
        target = folder / ("comic-%s.%s" % (secrets.token_hex(4), kind))
        try:
            if kind == "pdf":
                pipeline._write_pdf(target, folder / "pages", names)
            else:
                pipeline._write_cbz(target, folder / "pages", names, TARGET, True)
        except BaseException:
            target.unlink(missing_ok=True)
            raise
        return target, "%s-he.%s" % (job["title"], kind), ("application/pdf" if kind == "pdf"
                                                           else "application/vnd.comicbook+zip")


def _reason(page):
    text = next((w for w in page["warnings"] if w.startswith("error")), "")
    return ("unreadable" if "cannot read an image" in text else
            "invalid_answer" if "validation" in text or "ComicModelError" in text else
            "provider" if "provider" in text or "previous call" in text else "other")
