"""COMICS-SCREEN (audit/contracts/comics_screen.md): the service behind the comics window and its
routes. Offline: fake adapters, drawn pages."""
from __future__ import annotations

import io
import json
import re
import tempfile
import threading
import time
import unittest
import zipfile
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from PIL import Image

from scholarly_translation.comics import pipeline, service as cs
from scholarly_translation.ui import web_ui
from tests.comics.test_comic_pipeline import FakeConfigured, png, stub_stages


def cbz(pages=3, bad=()):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for n in range(1, pages + 1):
            archive.writestr("p%d.png" % n, b"not an image" if n in bad else
                             png(Image.new("RGB", (300 + n, 400), "white")))
    return buffer.getvalue()


class ServiceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "comics"
        patcher = mock.patch.object(pipeline, "default_stages", stub_stages)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.jobs = cs.ComicJobs(self.root)
        self.model = FakeConfigured()

    def add(self, content=None, name="ספר 1.cbz"):
        content = content or cbz()
        return self.jobs.add(name, io.BytesIO(content), len(content))["id"]

    def start(self, job_id, wait=True, jobs=None, **options):
        jobs = jobs or self.jobs
        options = dict({"source_language": "ja", "model": "gpt-6-luna", "reading": "own", "budget_usd": 5.0}, **options)
        configuration = jobs.configuration(job_id, options["model"], options["reading"])
        jobs.start(job_id, configuration, lambda role, request: self.model, **options)
        if wait:
            self.wait(jobs)
        return self.job(job_id, jobs)

    def wait(self, jobs=None):
        jobs, deadline = jobs or self.jobs, time.monotonic() + 60
        while (jobs._running or jobs._waiting) and time.monotonic() < deadline:
            for thread in threading.enumerate():        # each one starts the next in line as it ends
                if thread.name == "comic":
                    thread.join(60)
        self.assertFalse(jobs._running)

    def job(self, job_id, jobs=None):
        return next(c for c in (jobs or self.jobs).state()["comics"] if c["id"] == job_id)

    def refused(self, code, action, *arguments, **options):
        with self.assertRaises(cs.ComicServiceError) as caught:
            action(*arguments, **options)
        self.assertEqual(caught.exception.code, code)

    def test_a_comic_from_upload_to_download(self):
        job_id = self.add()
        self.assertEqual((self.job(job_id)["title"], self.job(job_id)["page_count"]), ("ספר 1", 3))
        done = self.start(job_id, pages="1-2")
        self.assertEqual((done["status"], done["reason"], done["done"]), ("done", None, [1, 2]))
        self.assertGreater(done["spent_usd"], 0)
        more = self.start(job_id, pages="")                          # the rest, without paying again
        self.assertEqual(more["done"], [1, 2, 3])
        self.assertEqual(self.model.calls.count("recognition"), 3)
        texts = self.jobs.page(job_id, 1)["texts"]
        self.assertEqual([t["source"] for t in texts], ["[source 1]", "[source 2]"])
        path, name, _ = self.jobs.download(job_id, "cbz")
        self.assertEqual(name, "ספר 1-he.cbz")
        self.assertIn("003.png", zipfile.ZipFile(path).namelist())
        self.assertTrue(self.jobs.download(job_id, "pdf")[0].read_bytes().startswith(b"%PDF"))
        folder = self.root / job_id
        self.assertNotIn("api_key", (folder / "job.json").read_text(encoding="utf-8"))
        self.jobs.delete(job_id)
        self.assertFalse(folder.exists())

    def test_the_reading_direction_is_the_one_chosen_at_the_start(self):
        with mock.patch.object(pipeline, "run_comic", side_effect=pipeline.run_comic) as run, \
                mock.patch.object(pipeline.comic_model, "recognition_prompt",
                                  side_effect=pipeline.comic_model.recognition_prompt) as prompt:
            manga = self.add()
            self.refused("invalid_direction", self.start, manga, source_language="en", right_to_left="yes")
            self.start(manga, source_language="en", right_to_left=True, pages="1")
            self.assertIn("manga", prompt.side_effect(*prompt.call_args.args).text)
            self.start(manga, source_language="en", right_to_left=False)         # stays as it was begun
            self.assertEqual([call.kwargs["right_to_left"] for call in run.call_args_list], [True, True])

    def test_a_bad_page_is_named_and_the_others_are_finished(self):
        job_id = self.add(cbz(3, bad=(2,)))
        job = self.start(job_id)
        self.assertEqual((job["status"], job["reason"], job["done"], job["failed"]),
                         ("done", "failed_pages", [1, 3], {"2": "unreadable"}))

    def test_a_failed_page_is_downloaded_as_in_the_source(self):
        self.model.bad_recognitions = pipeline.AUTO_ACCEPT_MAX_STREAK + 1
        job_id = self.add()
        with mock.patch.object(pipeline, "AUTO_RETRY_DELAYS", (0,)):
            job = self.start(job_id)
        self.assertEqual((job["done"], job["failed"]), ([2, 3], {"1": "invalid_answer"}))
        names = zipfile.ZipFile(self.jobs.download(job_id, "cbz")[0]).namelist()
        self.assertEqual(names[:3], ["001.png", "002.png", "003.png"])

    def test_pause_after_the_current_page_and_go_on(self):
        job_id = self.add()
        reading, go = threading.Event(), threading.Event()
        generate = self.model.generate

        def slow(prompt, model):
            reading.set()
            go.wait(20)
            return generate(prompt, model)
        self.model.generate = slow
        self.start(job_id, wait=False)
        self.assertTrue(reading.wait(20))
        self.refused("busy", self.start, job_id)
        second, third = self.add(name="b.cbz"), self.add(name="c.cbz")      # the others wait in line
        self.assertEqual([self.start(other, wait=False)["queue_position"] for other in (second, third)], [1, 2])
        self.refused("busy", self.jobs.delete, third)
        self.assertEqual((self.jobs.pause(third)["status"], self.job(second)["status"]), ("paused", "waiting"))
        self.refused("busy", self.jobs.delete, job_id)
        self.assertTrue(self.jobs.pause(job_id)["stopping"])
        go.set()
        self.wait()
        job = self.job(job_id)
        self.assertEqual((job["status"], job["reason"], job["done"]), ("paused", "user", [1]))
        self.assertEqual((self.job(second)["status"], self.job(third)["status"]), ("done", "paused"))   # its turn came
        self.assertEqual(self.start(job_id)["done"], [1, 2, 3])

    def test_the_budget_pauses_and_can_only_grow(self):
        job_id = self.add()
        job = self.start(job_id, budget_usd=0.0001)
        self.assertEqual((job["status"], job["reason"], job["done"], job["failed"]), ("paused", "budget", [], {}))
        self.refused("invalid_budget", self.start, job_id, budget_usd=0.00001)
        self.assertEqual(self.start(job_id, budget_usd=5.0)["status"], "done")

    def test_a_program_closed_in_the_middle_leaves_a_paused_comic(self):
        job_id = self.add()
        self.start(job_id, pages="1")
        path = self.root / job_id / "job.json"
        path.write_text(json.dumps(dict(json.loads(path.read_text(encoding="utf-8")), status="running")),
                        encoding="utf-8")
        again = cs.ComicJobs(self.root)
        self.assertEqual((self.job(job_id, again)["status"], self.job(job_id, again)["reason"]), ("paused", "closed"))
        self.assertEqual(self.start(job_id, jobs=again)["done"], [1, 2, 3])

    def test_refusals(self):
        self.refused("unsupported_file", self.add, name="x.exe")
        self.refused("unreadable_file", self.add, b"PK not a zip")
        empty = io.BytesIO()
        zipfile.ZipFile(empty, "w").close()
        self.refused("no_pages", self.add, empty.getvalue())
        self.assertEqual(list(self.root.iterdir()), [])              # nothing is left of a refused upload
        job_id = self.add()
        self.refused("invalid_pages", self.start, job_id, pages="9-12")
        self.refused("invalid_language", self.start, job_id, source_language="xx")
        self.refused("invalid_model", self.start, job_id, model="other")
        self.refused("invalid_budget", self.start, job_id, budget_usd=float("nan"))
        self.refused("not_found", self.jobs.delete, "../" + job_id)
        self.refused("not_found", self.jobs.image, job_id, 1)
        self.refused("no_finished_pages", self.jobs.download, job_id, "pdf")

    def test_estimates_follow_the_reader(self):
        for own_and_sol in cs.page_estimates().values():
            self.assertGreater(own_and_sol["own"], 0)
        luna = cs.page_estimates()["gpt-6-luna"]
        self.assertLess(luna["own"] * 3, luna["sol"])


class RouteTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        for patcher in (mock.patch.object(web_ui, "OUTPUT_ROOT", Path(temp.name) / "ui"),
                        mock.patch.dict("os.environ", {"OPENAI_API_KEY": "", "ANTHROPIC_API_KEY": ""})):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), web_ui.make_handler("token", account_factory=lambda: None))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = "http://127.0.0.1:%d" % self.server.server_port
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def post(self, route, body, token="token"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
        try:
            with urlopen(Request(self.url + route, data=data, headers={"X-UI-Token": token}), timeout=20) as response:
                return response.status, json.load(response)
        except HTTPError as error:
            return error.code, json.loads(error.read())

    def test_every_reason_has_words_on_the_screen(self):
        folder = Path(cs.__file__).parent
        script = (folder.parent / "ui" / "comics.js").read_text(encoding="utf-8")
        text = (folder / "service.py").read_text(encoding="utf-8")
        codes = set(re.findall(r'(?:require\([^\n]*?|ComicServiceError\(|[\s]{8,}and [^\n]*?)"([a-z_]+)"\)', text))
        codes |= set(re.findall(r'"reason"(?:\]|:) ?=? ?"([a-z_]+)"', text)) | {"missing_api_key", "failed_pages", "closed"}
        codes -= {"cbz", "sol"}          # values the same lines compare with
        self.assertGreater(len(codes), 14)
        self.assertEqual([c for c in sorted(codes) if c + ":" not in script], [])

    def test_page_and_its_files(self):
        with urlopen(self.url + "/comics", timeout=20) as response:
            page = response.read().decode("utf-8")
        self.assertIn('"token": "token"', page)
        for name, kind in (("comics.js", "text/javascript"), ("comics.css", "text/css"),
                           ("whats_new.json", "application/json")):
            with urlopen("%s/%s" % (self.url, name), timeout=20) as response:
                self.assertTrue(response.headers["Content-Type"].startswith(kind))

    def test_upload_state_start_without_a_key_and_delete(self):
        self.assertEqual(self.post("/comics/upload?name=a.cbz", cbz(), token="other")[0], 403)
        self.assertEqual(self.post("/comics/upload?name=a.txt", b"x")[1]["code"], "unsupported_file")
        status, job = self.post("/comics/upload?name=a.cbz", cbz())
        self.assertEqual((status, job["page_count"]), (200, 3))
        state = self.post("/comics/state", {})[1]
        self.assertEqual([c["id"] for c in state["comics"]], [job["id"]])
        self.assertEqual(state["keys_available"], {"openai": False, "anthropic": False})
        start = {"id": job["id"], "source_language": "ja", "model": "gpt-6-luna", "reading": "own", "budget_usd": 1}
        self.assertEqual(self.post("/comics/start", start), (400, {"error": "הפעולה לא הושלמה.", "code": "missing_api_key"}))
        self.assertEqual(self.post("/comics/image", {"id": job["id"], "page": 1})[1]["code"], "not_found")
        self.assertEqual(self.post("/comics/delete", {"id": job["id"]})[0], 200)


if __name__ == "__main__":
    unittest.main()
