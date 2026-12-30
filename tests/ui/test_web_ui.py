import json
import tempfile
import threading
import time
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from scholarly_translation.ui import web_ui
from scholarly_translation.ui.web_ui import make_handler


class BrowserShellTests(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler("test-token"))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def post(self, route, payload, token="test-token"):
        request = Request(
            self.url + route,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "X-UI-Token": token,
                     "Origin": self.url},
            method="POST",
        )
        with urlopen(request, timeout=15) as response:
            return json.load(response)

    def test_a_wrong_token_is_refused(self):
        with self.assertRaises(HTTPError) as caught:
            self.post("/document-config", {}, token="bad")
        self.assertEqual(caught.exception.code, 403)


class DocumentFlowHTTPTests(unittest.TestCase):
    post = BrowserShellTests.post
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.output_patch = patch.object(web_ui, "OUTPUT_ROOT", Path(self.temp.name))
        self.output_patch.start()
        self._cross_review_stub = patch("scholarly_translation.translate.chapter_pipeline.cross_review_available", create=True, return_value=False)
        self._cross_review_stub.start()
        self.addCleanup(self._cross_review_stub.stop)
        BrowserShellTests.setUp(self)

    def tearDown(self):
        BrowserShellTests.tearDown(self)
        self.output_patch.stop()
        self.temp.cleanup()

    def test_document_lifecycle_download_and_optional_review(self):
        sample = self.post("/document-sample", {})
        request = Request(self.url + "/upload?name=uploaded.pdf",
                          data=Path(sample["path"]).read_bytes(),
                          headers={"X-UI-Token": "test-token", "Origin": self.url}, method="POST")
        with urlopen(request) as response:
            uploaded = json.load(response)
        started = self.post("/document-translate", {"path": uploaded["path"],
                            "settings": {"model": "auto", "quality": "fast", "language": "en", "budget_usd": 2}})
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            job = self.post("/document-job", started)
            if job["status"] not in ("queued", "reading", "translating", "reviewing", "rebuilding"):
                break
            time.sleep(.02)
        self.assertEqual(job["status"], "completed")
        self.assertFalse(job["approved"])
        self.assertFalse(job["source_reviewed"])
        self.assertEqual(self.post("/document-recent", {})["job"]["job_id"], job["job_id"])
        request = Request(self.url + "/document-download", data=json.dumps({**started, "format": "pdf"}).encode(),
                          headers={"X-UI-Token": "test-token", "Origin": self.url}, method="POST")
        with urlopen(request) as response:
            self.assertIn("attachment", response.headers["Content-Disposition"])
            self.assertTrue(response.read().startswith(b"%PDF"))
        edit = {**started, "unit_index": 0, "target_text": "עריכה אנושית של התרגום", "expected_revision": 0}
        revised = self.post("/document-review", edit)
        self.assertEqual(revised["revision"], 1)
        self.assertFalse(revised["approved"])
        with self.assertRaises(HTTPError) as caught:
            self.post("/document-review", edit)
        self.assertEqual(caught.exception.code, 400)

    def test_document_guards_and_live_consent(self):
        with self.assertRaises(HTTPError) as caught:
            self.post("/document-config", {}, token="bad")
        self.assertEqual(caught.exception.code, 403)
        for path in (str(Path(__file__).resolve()), "../outside.pdf"):
            with self.assertRaises(HTTPError) as caught:
                self.post("/document-translate", {"path": path, "settings": {"model": "auto"}})
            self.assertEqual(caught.exception.code, 400)
        sample = self.post("/document-sample", {})
        request = Request(self.url + "/upload?name=guard.pdf",
                          data=Path(sample["path"]).read_bytes(),
                          headers={"X-UI-Token": "test-token", "Origin": self.url}, method="POST")
        with urlopen(request) as response:
            uploaded = json.load(response)
        with self.assertRaises(HTTPError) as caught:
            self.post("/document-translate", {"path": uploaded["path"], "settings": {
                      "model": "configured", "quality": "fast", "language": "en", "budget_usd": 2}})
        self.assertEqual(caught.exception.code, 400)
        with self.assertRaises(HTTPError) as caught:
            self.post("/document-translate", {"path": uploaded["path"], "settings": {
                      "model": "invented-model", "quality": "fast", "language": "en", "budget_usd": 2}})
        self.assertEqual(caught.exception.code, 400)

    def test_model_list_is_populated_from_a_supplied_model_config_file_not_hard_coded(self):
        model_config = {
            "schema_version": 1,
            "providers": {"mock": {"type": "mock"}},
            "models": {"translator": {"provider": "mock", "model": "mock-translation-1",
                                      "capabilities": {"context_window": 8000, "usable_context_tokens": 6000}}},
        }
        with tempfile.TemporaryDirectory() as temp:
            config_path = Path(temp) / "model_config.json"
            config_path.write_text(json.dumps(model_config), encoding="utf-8")
            server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler("test-token", str(config_path)))
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                url = f"http://127.0.0.1:{server.server_port}"
                request = Request(url + "/document-config", data=json.dumps({}).encode(),
                                  headers={"Content-Type": "application/json", "X-UI-Token": "test-token",
                                           "Origin": url}, method="POST")
                with urlopen(request, timeout=15) as response:
                    config = json.load(response)
            finally:
                server.shutdown()
                server.server_close()
                thread.join()
        self.assertTrue(config["model_config_available"])
        # And with no model-config file supplied at all (the default server in setUp), Auto still works.
        self.assertFalse(self.post("/document-config", {})["model_config_available"])

    def test_every_answer_with_a_job_carries_what_the_page_shows(self):
        sample = self.post("/document-sample", {})
        started = self.post("/document-translate", {"path": sample["path"],
                            "settings": {"model": "auto", "quality": "fast", "language": "en", "budget_usd": 2}})
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and self.post("/document-job", started)["status"] != "completed":
            time.sleep(.02)
        shown = self.post("/document-job", started)
        edited = self.post("/document-review", {**started, "unit_index": 0, "target_text": "עריכה", "expected_revision": 0})
        self.assertEqual(set(shown) - set(edited), set())
        self.assertIn("review_suggestions", edited)

    def test_an_upload_the_disk_refuses_gets_an_answer_and_leaves_nothing(self):
        request = Request(self.url + "/upload?name=a.pdf", data=b"x" * 200000,
                          headers={"X-UI-Token": "test-token", "Origin": self.url}, method="POST")
        with patch.object(Path, "open", side_effect=OSError(28, "No space left")):
            with self.assertRaises(HTTPError) as caught:
                urlopen(request, timeout=15)
        self.assertEqual(caught.exception.code, 400)
        self.assertIn("error", json.load(caught.exception))
        self.assertEqual(list((Path(self.temp.name) / "uploads").iterdir()), [])


if __name__ == "__main__":
    unittest.main()
