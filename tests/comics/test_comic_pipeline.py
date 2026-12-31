"""COMIC pipeline (audit/contracts/comic_translation.md): input loading, mock end-to-end,
resume without resend, overflow shortening, failure isolation and automatic retry.
Offline: detection/typesetting are stubs, models are fake adapters."""
from __future__ import annotations

import hashlib
import io
import json
import re
import tempfile
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas

from scholarly_translation.comics import pipeline as cp
from scholarly_translation.comics import records
from scholarly_translation.models.adapter import TextGenerationResult
from tests.comic_fixtures import LATIN_FONT, make_page

CONFIG = {"schema_version": 1,
          "providers": {"fake": {"type": "openai", "credential_env": "FAKE_TEST_API_KEY"}},
          "models": {role: {"provider": "fake", "model": "fake-vision-1",
                            "capabilities": {"context_window": 200000, "usable_context_tokens": 200000,
                                             "max_output_tokens": 16384}}
                     for role in ("translator", "semantic_reviewer", "chapter_qa")}}


def png(image):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def stub_stages(limit=1000, calls=None):
    """Two fixed candidates per page, a capacity/fit that overflows beyond ``limit`` characters."""
    def detect(image):
        w, h = image.size
        return [{"bbox": [w // 10, h // 10, w // 3, h // 5], "interior": None, "background": [255, 255, 255],
                 "plain_background": True, "line_height": 20.0, "confidence": 0.9},
                {"bbox": [w // 2, h // 2, w * 3 // 4, h * 3 // 5], "interior": None, "background": [255, 255, 255],
                 "plain_background": True, "line_height": 20.0, "confidence": 0.9}]

    def snap(image, box):
        return {"bbox": list(box), "interior": None, "background": [255, 255, 255], "plain_background": True,
                "line_height": 20.0, "confidence": 0.5}

    def fit(region, text, font, rtl, page_height, page_width=None):
        if calls is not None:
            calls.append(("fit", region["region_id"], text))
        return {"style": "bubble", "font_size": 20, "line_height": 24, "lines": [{"text": text, "x": 0, "y": 0,
                                                                                   "width": 10}],
                "box": list(region["bbox"]), "overflow": len(text) > limit}

    def render(image, regions):
        out = image.copy()
        draw = ImageDraw.Draw(out)
        for region in regions:
            draw.rectangle(region["bbox"], fill=(200, 255, 200))
        return out
    return SimpleNamespace(DETECT_VERSION="stub-detect@1", TYPESET_VERSION="stub-typeset@1",
                           detect_candidates=detect, snap_region=snap, font_for=lambda code: LATIN_FONT,
                           min_font_px=lambda h: 12, capacity=lambda region, font, rtl, h: 50, fit=fit,
                           render_page=render)


class FakeConfigured:
    """A 'real' provider stand-in: metered completed results, valid JSON derived from the prompt."""

    def __init__(self, bad_recognitions=0, transport_failures=0, translation_text=None, review=None,
                 correction="תיקון מלא", reading=None):
        self.mock = cp.MockComicAdapter()
        self.calls = []
        self.bad_recognitions, self.transport_failures = bad_recognitions, transport_failures
        self.translation_text = translation_text
        self.review = review            # callable(prompt_text) -> list of issues for the first review
        self.correction, self.reading = correction, reading
        self.reviews = 0

    def kind(self, text):
        return ("recognition" if text.startswith("# Comic Text Recognition")
                else "shorten" if text.startswith("# Comic Shortening")
                else "review" if text.startswith("# Comic Independent Review")
                else "correction" if text.startswith("# Comic Correction")
                else "reread" if text.startswith("# Comic Source Re-reading") else "translation")

    def generate(self, prompt, model):
        kind = self.kind(str(prompt))
        self.calls.append(kind)
        if self.transport_failures:
            self.transport_failures -= 1
            return TextGenerationResult("failed_transport", None, {"input": 100, "output": 0}, model, 0.0,
                                        error="connection reset")
        if kind == "recognition" and self.bad_recognitions:
            self.bad_recognitions -= 1
            return TextGenerationResult("completed", "I cannot read this page.", {"input": 100, "output": 5},
                                        model, 0.0)
        raw = self.mock.generate(prompt, "mock-translation-1")
        text = raw.text
        ids = re.findall(r'^\{"id": "([^"]+)"', str(prompt), re.M)
        if kind == "review":
            self.reviews += 1
            issues = self.review(str(prompt)) if self.review and self.reviews == 1 else []
            text = json.dumps({"verdict": "REVISE" if issues else "PASS", "issues": issues}, ensure_ascii=False)
        elif kind == "correction":
            text = json.dumps({"translations": [{"id": i, "text": self.correction} for i in ids]}, ensure_ascii=False)
        elif kind == "reread":
            text = json.dumps({"readings": [{"id": i, "text": self.reading} for i in ids]})
        if kind == "translation" and self.translation_text:
            body = json.loads(text)
            for item in body["translations"]:
                item["text"] = self.translation_text
            text = json.dumps(body, ensure_ascii=False)
        return TextGenerationResult("completed", text, {"input": 120, "output": 60}, model, 0.0,
                                    observed_provider="fake")


class TempCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def write_pages(self, folder, names=("1.png", "2.png"), scale=0.4):
        folder.mkdir(parents=True, exist_ok=True)
        for i, name in enumerate(names):
            image = make_page(scale).image if i % 2 == 0 else Image.new("RGB", (300 + i, 500), (240, 240, 250))
            image.save(folder / name)
        return folder


class InputTests(TempCase):
    def names(self, path, stack=None):
        import contextlib
        with contextlib.ExitStack() as stack:
            return [name for name, _ in cp.open_input(path, stack)]

    def test_natural_sort_folder_ignores_other_files(self):
        folder = self.write_pages(self.root / "in", ["10.png", "2.png", "1.png", "page 3.jpg"])
        (folder / "notes.txt").write_text("x")
        self.assertEqual(self.names(folder), ["1.png", "2.png", "10.png", "page 3.jpg"])

    def test_single_image(self):
        folder = self.write_pages(self.root / "in", ["a.png"])
        self.assertEqual(self.names(folder / "a.png"), ["a.png"])

    def test_cbz_in_memory_with_traversal_and_junk_ignored(self):
        data = png(Image.new("RGB", (50, 60), "white"))
        path = self.root / "book.cbz"
        with zipfile.ZipFile(path, "w") as archive:
            for name in ("ch/10.png", "ch/2.png", "../evil.png", "/abs.png", "C:/drive.png", "ch/notes.txt",
                         "__MACOSX/ch/3.png", "ch\\..\\..\\up.png"):
                archive.writestr(name, data)
        import contextlib
        with contextlib.ExitStack() as stack:
            sources = cp.open_input(path, stack)
            self.assertEqual([n for n, _ in sources], ["2.png", "10.png"])
            image, raw = sources[0][1]()
            self.assertEqual(image.size, (50, 60))
            self.assertEqual(raw, data)
        self.assertFalse((self.root.parent / "evil.png").exists())

    def test_pdf_pages_rendered(self):
        path = self.root / "two.pdf"
        pdf = canvas.Canvas(str(path), pagesize=(200, 300))
        for label in ("one", "two"):
            pdf.drawString(50, 150, label)
            pdf.showPage()
        pdf.save()
        import contextlib
        with contextlib.ExitStack() as stack:
            sources = cp.open_input(path, stack)
            self.assertEqual(len(sources), 2)
            image, raw = sources[1][1]()
            self.assertEqual(image.size, (400, 600))     # 2x render
            self.assertTrue(raw.startswith(b"\x89PNG"))

    def test_bad_inputs(self):
        import contextlib
        with contextlib.ExitStack() as stack:
            with self.assertRaises(cp.ComicPipelineError):
                cp.open_input(self.root / "missing.png", stack)
            bad = self.root / "x.txt"
            bad.write_text("x")
            with self.assertRaises(cp.ComicPipelineError):
                cp.open_input(bad, stack)

    def test_pages_spec(self):
        self.assertEqual(cp.parse_pages("1-3,8"), {1, 2, 3, 8})
        self.assertEqual(cp.parse_pages("2-4,9", 5), {2, 3, 4})
        self.assertEqual(cp.parse_pages("4-9999999999999", 5), {4, 5})     # never counts to the end of it
        self.assertIsNone(cp.parse_pages(None))
        for bad in ("a", "3-1", "0", "1-"):
            with self.assertRaises(cp.ComicPipelineError):
                cp.parse_pages(bad)
        with self.assertRaises(cp.ComicPipelineError):
            cp.parse_pages("9", 5)


class MockEndToEndTests(TempCase):
    def test_outputs_and_valid_comic(self):
        src = self.write_pages(self.root / "in")
        before = {p.name: p.read_bytes() for p in src.iterdir()}
        out = self.root / "out"
        notebook = self.root / "nb.json"
        progress = []
        comic = cp.run_comic(src, out, "en", "he", stages=stub_stages(), notebook_path=notebook,
                             progress=lambda *a: progress.append(a))
        for name in ("pages/001.png", "pages/002.png", "originals/001.png", "comic.cbz", "comic.pdf", "comic.json",
                     "review.html"):
            self.assertTrue((out / name).is_file(), name)
        loaded = json.loads((out / "comic.json").read_text(encoding="utf-8"))
        records.validate_comic(loaded)
        self.assertEqual([p["status"] for p in loaded["pages"]], ["rendered", "rendered"])
        region = loaded["pages"][0]["regions"][0]
        self.assertEqual(region["source_text"], "[source 1]")
        self.assertTrue(region["translation"]["text"].startswith("[\u05ea\u05e8\u05d2\u05d5\u05dd-"))
        self.assertEqual(region["translation"]["status"], "ok")
        self.assertEqual(progress[-1], (2, 2, "p002"))
        with zipfile.ZipFile(out / "comic.cbz") as archive:
            self.assertEqual(archive.namelist(), ["001.png", "002.png", "ComicInfo.xml"])
            self.assertIn(b"YesAndRightToLeft", archive.read("ComicInfo.xml"))       # Hebrew: pages turn RTL
        self.assertTrue((out / "comic.pdf").read_bytes().startswith(b"%PDF"))
        review = (out / "review.html").read_text(encoding="utf-8")
        self.assertIn('href="originals/001.png"', review)
        self.assertIn('dir="rtl"', review)
        self.assertIn("[source 1]", review)
        self.assertIn("Mock run", review)
        self.assertEqual(json.loads(notebook.read_text(encoding="utf-8")), {"characters": [], "terms": [], "story": ""})
        self.assertEqual({p.name: p.read_bytes() for p in src.iterdir()}, before)     # sources untouched
        translated = Image.open(out / "pages" / "001.png").convert("RGB")
        # English into Hebrew: the page is mirrored, so the region is drawn at its mirrored place
        self.assertTrue(comic["pages"][0]["mirrored"])
        self.assertEqual(translated.getpixel((translated.width - region["bbox"][0] - 2, region["bbox"][1] + 1)),
                         (200, 255, 200))
        self.assertEqual(comic["pages"][0]["versions"]["detect"], "stub-detect@1")

    def test_long_comic_pdf_holds_every_page(self):
        import pypdfium2
        names = []
        for i in range(9):                                  # more than one batch
            names.append("%d.png" % i)
            Image.new("RGB", (150 + i, 300), (i * 20, 0, 0)).save(self.root / names[-1])
        cp._write_pdf(self.root / "all.pdf", self.root, names)
        with pypdfium2.PdfDocument(str(self.root / "all.pdf")) as document:
            widths = [round(document[i].get_size()[0] * 150 / 72) for i in range(len(document))]
        self.assertEqual(widths, list(range(150, 159)))

    def test_pages_subset_keeps_numbering(self):
        src = self.write_pages(self.root / "in", ["1.png", "2.png", "3.png"])
        comic = cp.run_comic(src, self.root / "out", "en", "he", pages="2-3", stages=stub_stages())
        self.assertEqual([p["page_id"] for p in comic["pages"]], ["p002", "p003"])
        self.assertTrue((self.root / "out" / "pages" / "003.png").is_file())
        self.assertFalse((self.root / "out" / "pages" / "001.png").exists())

    def test_notebook_read_at_start_and_written(self):
        src = self.write_pages(self.root / "in", ["1.png"])
        notebook = self.root / "nb.json"
        notebook.write_text(json.dumps({"characters": [{"name": "Dana", "target_name": "דנה", "gender": "female",
                                                         "note": ""}], "terms": []}), encoding="utf-8")
        comic = cp.run_comic(src, self.root / "out", "en", "he", stages=stub_stages(), notebook_path=notebook)
        self.assertEqual(comic["notebook"]["characters"][0]["target_name"], "דנה")
        self.assertEqual(json.loads(notebook.read_text(encoding="utf-8")), comic["notebook"])

    def test_cli_runs_and_prints_ascii(self):
        import contextlib
        src = self.write_pages(self.root / "in", ["1.png"])
        buffer = io.StringIO()
        with mock.patch.object(cp, "default_stages", lambda: stub_stages()), contextlib.redirect_stdout(buffer):
            code = cp.main([str(src), "--out", str(self.root / "out"), "--source-language", "en", "--target", "he"])
        self.assertEqual(code, 0)
        self.assertIn("pages: 1 (rendered 1)", buffer.getvalue())
        buffer.getvalue().encode("cp1252")

    def test_configured_needs_a_config(self):
        src = self.write_pages(self.root / "in", ["1.png"])
        with self.assertRaises(cp.ComicPipelineError):
            cp.run_comic(src, self.root / "out", "en", "he", model="configured", stages=stub_stages())


class ConfiguredTests(TempCase):
    def setUp(self):
        super().setUp()
        self.config = self.root / "model.json"
        self.config.write_text(json.dumps(CONFIG), encoding="utf-8")
        self.src = self.write_pages(self.root / "in")

    def run_comic(self, model, out="out", stages=None, **extra):
        return cp.run_comic(self.src, self.root / out, "en", "he", model="configured", model_config=self.config,
                            budget_usd=5.0, stages=stages or stub_stages(), adapter_factory=lambda r, d: model,
                            sleep=lambda s: None, **dict({"review": False}, **extra))

    def status(self):
        from scholarly_translation.budget.runtime_controls import ControlStore
        job_id = "comic-" + hashlib.sha256(b"in|en|he").hexdigest()[:12]
        store = ControlStore(self.root / "out" / ".state" / "controls.sqlite3", create=False)
        try:
            return store.status(job_id)
        finally:
            store.close()

    @staticmethod
    def issue(label, category="over_literal", severity="MINOR", span="", fix="תיקון", source_span="x"):
        return {"id": label, "category": category, "severity": severity, "source_span": source_span,
                "translation_span": span, "problem": "a problem", "suggested_correction": fix}

    def test_span_found_is_replaced_without_a_call_then_rechecked(self):
        model = FakeConfigured(review=lambda prompt: [self.issue("P1.1", span="תרגום-דמה", fix="נוסח טוב")])
        comic = self.run_comic(model, pages="1", review=True)
        self.assertEqual(model.calls, ["recognition", "translation", "review", "review"])   # critic + recheck
        translation = comic["pages"][0]["regions"][0]["translation"]
        self.assertEqual(translation["text"], "[נוסח טוב 1]")
        self.assertEqual(translation["review"]["applied"][0]["method"], "span")
        self.assertTrue(translation["review"]["previous"].startswith("[תרגום-דמה"))
        again = self.run_comic(model, pages="1", review=True)            # replayed: no new calls
        self.assertEqual(len(model.calls), 4)
        self.assertEqual(again["pages"][0]["regions"][0]["translation"]["text"], "[נוסח טוב 1]")

    def test_missing_span_goes_to_one_correction_call(self):
        model = FakeConfigured(review=lambda prompt: [self.issue("P1.1", span="לא קיים", severity="MAJOR"),
                                                      self.issue("P1.2", span="גם לא", category="mistranslation")])
        comic = self.run_comic(model, pages="1", review=True, recheck=False)
        self.assertEqual(model.calls, ["recognition", "translation", "review", "correction"])
        regions = comic["pages"][0]["regions"]
        self.assertEqual([r["translation"]["text"] for r in regions], ["תיקון מלא", "תיקון מלא"])
        self.assertEqual(regions[0]["translation"]["review"]["applied"][0]["method"], "correction")

    def test_review_suggestions_rule(self):
        model = FakeConfigured(review=lambda prompt: [
            self.issue("P1.1", category="completeness", span="תרגום-דמה"),
            self.issue("P1.2", category="consistency", severity="MINOR", span="תרגום-דמה")])
        comic = self.run_comic(model, pages="1", review=True)
        self.assertEqual(model.calls, ["recognition", "translation", "review"])   # nothing applied, no recheck
        for region in comic["pages"][0]["regions"]:
            self.assertTrue(region["translation"]["text"].startswith("[תרגום-דמה"))
            self.assertEqual(len(region["translation"]["review"]["notes"]), 1)

    def test_doubtful_source_is_reread_and_retranslated(self):
        model = FakeConfigured(review=lambda prompt: [self.issue("P1.2", category="source_reading",
                                                                 source_span="SOBREVOLABAN", fix="")],
                               reading="Corrected reading")
        comic = self.run_comic(model, pages="1", review=True, recheck=False)
        self.assertEqual(model.calls, ["recognition", "translation", "review", "reread", "translation"])
        region = comic["pages"][0]["regions"][1]
        self.assertEqual(region["source_text"], "Corrected reading")
        self.assertEqual(region["source_reread"]["previous"], "[source 2]")
        self.assertEqual(region["translation"]["review"]["applied"][0]["method"], "reread")
        self.assertEqual(comic["pages"][0]["regions"][0]["source_text"], "[source 1]")

    def test_review_unit_sizes(self):
        for unit, reviews in (("page", 2), ("pages:2", 1), ("panel", 4)):
            with self.subTest(unit):
                model = FakeConfigured()
                self.run_comic(model, out="out-" + unit.replace(":", "-"), review=True, review_unit=unit)
                self.assertEqual(model.calls.count("review"), reviews)
        with self.assertRaises(Exception):
            self.run_comic(FakeConfigured(), out="bad", review=True, review_unit="pages:1")

    def test_catalogue_specs_build_a_configuration(self):
        configuration = cp.catalogue_configuration("openai:gpt-6.1-sol:high", "openai:gpt-6-luna:xhigh")
        self.assertEqual(configuration.models["translator"].model, "gpt-6.1-sol")
        self.assertEqual(configuration.models["translator"].capabilities.reasoning, "high")
        self.assertEqual(configuration.models["semantic_reviewer"].model, "gpt-6-luna")
        for bad in ("gpt-6-luna", "openai:no-such-model", "openai:gpt-6-luna:enormous"):
            with self.assertRaises(cp.ComicPipelineError):
                cp.catalogue_configuration(bad)

    def test_rerun_makes_no_new_calls(self):
        model = FakeConfigured()
        first = self.run_comic(model)
        self.assertEqual(model.calls, ["recognition", "translation"] * 2)
        before = (self.root / "out" / "comic.json").read_text(encoding="utf-8")
        again = self.run_comic(model)
        self.assertEqual(len(model.calls), 4)
        self.assertEqual((self.root / "out" / "comic.json").read_text(encoding="utf-8"), before)
        self.assertEqual(first["pages"][0]["regions"][0]["translation"], again["pages"][0]["regions"][0]["translation"])

    def test_overflow_triggers_exactly_one_shorten_call(self):
        model = FakeConfigured()
        calls = []
        comic = self.run_comic(model, stages=stub_stages(limit=12, calls=calls), pages="1")
        self.assertEqual(model.calls, ["recognition", "translation", "shorten"])
        regions = comic["pages"][0]["regions"]
        self.assertEqual([r["translation"]["status"] for r in regions], ["ok", "ok"])
        self.assertTrue(all(r["translation"]["text"].startswith("[\u05e7\u05e6\u05e8-") for r in regions))
        self.assertEqual(len([c for c in calls if c[0] == "fit"]), 4)       # fit, then re-fit of both
        self.assertEqual(comic["pages"][0]["status"], "rendered")

    def test_overflow_that_remains_is_reported(self):
        model = FakeConfigured()
        comic = self.run_comic(model, stages=stub_stages(limit=3), pages="1")
        self.assertEqual(model.calls.count("shorten"), 1)
        regions = comic["pages"][0]["regions"]
        self.assertEqual([r["translation"]["status"] for r in regions], ["overflow", "overflow"])
        self.assertIn("overflow", regions[0]["warnings"])
        self.assertEqual(regions[0]["warnings"].count("overflow"), 1)

    def test_failing_validator_fails_one_page_only(self):
        model = FakeConfigured(bad_recognitions=cp.AUTO_ACCEPT_MAX_STREAK + 1)
        comic = self.run_comic(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["failed", "rendered"])
        self.assertTrue(any(w.startswith("error: ") for w in comic["pages"][0]["warnings"]))
        self.assertEqual(model.calls.count("recognition"), cp.AUTO_ACCEPT_MAX_STREAK + 2)
        self.assertTrue((self.root / "out" / "pages" / "001.png").is_file())      # failed page keeps its original
        self.assertIn("This page failed", (self.root / "out" / "review.html").read_text(encoding="utf-8"))
        records.validate_comic(comic)
        # A rerun neither resends the failed page's calls nor the finished page's.
        calls = len(model.calls)
        model.bad_recognitions = 0
        again = self.run_comic(model)
        self.assertEqual(again["pages"][1]["status"], "rendered")
        self.assertEqual(again["pages"][0]["status"], "rendered")           # a fresh attempt succeeds
        # Page 1 recognition + translation are new; page 2 is only asked again for its translation,
        # whose prompt now carries page 1's summary (a changed prompt is a new step, never a stale replay).
        self.assertEqual(model.calls[calls:], ["recognition", "translation", "translation"])

    def test_cheap_failure_is_retried_automatically(self):
        slept = []
        model = FakeConfigured(transport_failures=1)
        comic = cp.run_comic(self.src, self.root / "out", "en", "he", model="configured", model_config=self.config,
                             budget_usd=5.0, stages=stub_stages(), adapter_factory=lambda r, d: model,
                             sleep=slept.append, pages="1")
        self.assertEqual(comic["pages"][0]["status"], "rendered")
        self.assertEqual(model.calls, ["recognition", "recognition", "translation", "review"])   # review on by default
        self.assertEqual(slept, [cp.AUTO_RETRY_DELAYS[0]])

    def test_killed_run_resumes_and_keeps_the_lost_call_on_the_account(self):
        class Killed(FakeConfigured):
            def generate(self, prompt, model):
                if len(self.calls) == 2:
                    raise KeyboardInterrupt
                return super().generate(prompt, model)
        with self.assertRaises(KeyboardInterrupt):
            self.run_comic(Killed())
        held = self.status()["held_usd"]
        self.assertGreater(held, 0)
        model = FakeConfigured()
        comic = self.run_comic(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["rendered", "rendered"])
        self.assertEqual(model.calls, ["recognition", "translation"])       # page 1 is replayed
        self.assertGreaterEqual(self.status()["list_estimated_spent_usd"], held)

    def test_lost_call_that_may_have_cost_a_dollar_waits_for_a_person(self):
        class Killed(FakeConfigured):
            def generate(self, prompt, model):
                raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.run_comic(Killed())
        model = FakeConfigured()
        with mock.patch.object(cp, "AUTO_ACCEPT_BELOW_USD", self.status()["held_usd"]):
            comic = self.run_comic(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["failed", "failed"])
        self.assertEqual(model.calls, [])

    def test_unexpected_adapter_error_is_one_failed_attempt(self):
        class Broken(FakeConfigured):
            broken = False

            def generate(self, prompt, model):
                if len(self.calls) == 2 and not self.broken:
                    self.broken = True
                    raise RuntimeError("socket")
                return super().generate(prompt, model)
        model = Broken()
        comic = self.run_comic(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["rendered", "rendered"])
        self.assertEqual(model.calls, ["recognition", "translation"] * 2)

    def test_cut_off_answer_is_resent_with_twice_the_room(self):
        caps, cut = [], [2]

        class Cut(FakeConfigured):
            def generate(self, prompt, model):
                if cut[0]:
                    cut[0] -= 1
                    self.calls.append("cut")
                    return TextGenerationResult("failed_truncated", '{"regions": [', {"input": 100, "output": 9000},
                                                model, 0.0, observed_provider="fake")
                return super().generate(prompt, model)
        model = Cut()
        run = lambda: cp.run_comic(self.src, self.root / "out", "en", "he", model="configured",
                                   model_config=self.config, budget_usd=5.0, stages=stub_stages(), review=False,
                                   sleep=lambda s: None, pages="1",
                                   adapter_factory=lambda r, d: (caps.append(d.max_output_tokens), model)[1])
        self.assertEqual(run()["pages"][0]["status"], "rendered")
        self.assertEqual(caps[:3], [8992, 16384, 16384])         # doubled, within the model's own limit
        self.assertEqual(model.calls, ["cut", "cut", "recognition", "translation"])
        self.assertEqual(run()["pages"][0]["status"], "rendered")
        self.assertEqual(len(model.calls), 4)                    # a rerun walks the same attempts

    def reasoning_context(self, journal):
        selection = SimpleNamespace(model="gpt-6-luna", capabilities=SimpleNamespace(
            max_output_tokens=128000, usable_context_tokens=1000000, reasoning="medium"))
        configuration = SimpleNamespace(resolve=lambda role: (selection, None), models={"translator": selection})
        return cp._Context("job", configuration, None, journal, 1.0, None, None)

    def test_reasoning_gets_its_own_room_unless_the_answer_is_already_paid_for(self):
        rows = []
        ctx = self.reasoning_context(SimpleNamespace(job_steps=lambda job: rows))
        self.assertEqual(ctx._first_cap("s", "p", {"page": 1}, 8000, "translator"), 8000 + 16384)
        rows.append({"stage": "s", "call_output_cap": 8000, "model": "gpt-6-luna", "status": "completed",
                     "dependencies_json": json.dumps({"inputs": {"page": 1, "attempt": 2}})})
        self.assertEqual(ctx._first_cap("s", "p", {"page": 1}, 8000, "translator"), 8000)
        self.assertEqual(ctx._first_cap("s", "p", {"page": 2}, 8000, "translator"), 8000 + 16384)

    def test_a_small_budget_leaves_out_the_room_for_reasoning(self):
        ctx = self.reasoning_context(SimpleNamespace(job_steps=lambda job: []))
        ctx.store = SimpleNamespace(status=lambda job: {"list_estimated_spent_usd": 0.0, "held_usd": 0.0,
                                                        "stopped": False})
        caps, affordable = [], [10000]

        def controlled(job, role, stage, prompt, configuration, cap, *rest):
            caps.append(cap)
            if cap > affordable[0]:
                raise cp.TranslationBudgetError("persistent list-price reservation limit reached")
            return "answer", False
        with mock.patch.object(cp.chapter_pipeline, "_controlled", controlled):
            self.assertEqual(ctx.call("s", "p", None, {}, 8000, "translator"), "answer")
            self.assertEqual(caps, [8000 + 16384, 8000])
            affordable[0] = 100
            with self.assertRaises(cp.TranslationBudgetError):
                ctx.call("s", "p", None, {}, 8000, "translator")
        self.assertTrue(ctx.stopped)

    def test_rerun_with_a_model_of_another_output_limit(self):
        self.run_comic(FakeConfigured())
        config = json.loads(json.dumps(CONFIG))
        for entry in config["models"].values():
            entry["model"], entry["capabilities"]["max_output_tokens"] = "fake-vision-2", 32000
        self.config.write_text(json.dumps(config), encoding="utf-8")
        model = FakeConfigured()
        comic = self.run_comic(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["rendered", "rendered"])
        self.assertEqual(model.calls, ["recognition", "translation"] * 2)

    def test_findings_beside_a_source_doubt_are_kept(self):
        def findings(prompt):
            return [self.issue("P1.1", category="source_reading", source_span="source", fix=""),
                    self.issue("P1.1", category="mistranslation", severity="CRITICAL", span="תרגום-דמה",
                               fix="נוסח טוב")]
        model = FakeConfigured(review=findings, reading="[source 1]")          # the reading is confirmed
        translation = self.run_comic(model, pages="1", review=True)["pages"][0]["regions"][0]["translation"]
        self.assertEqual(translation["text"], "[נוסח טוב 1]")
        self.assertEqual(translation["review"]["applied"][0]["severity"], "CRITICAL")
        model = FakeConfigured(review=findings, reading="Something else")
        translation = self.run_comic(model, out="new", pages="1", review=True)["pages"][0]["regions"][0]["translation"]
        self.assertEqual([i["severity"] for i in translation["review"]["notes"]], ["CRITICAL"])
        self.assertNotIn("נוסח טוב", translation["text"])                       # retranslated from the new reading
        self.assertIn("note mistranslation/CRITICAL", (self.root / "new" / "review.html").read_text(encoding="utf-8"))

    def test_budget_exhaustion_stops_the_remaining_pages(self):
        model = FakeConfigured()
        comic = cp.run_comic(self.src, self.root / "out", "en", "he", model="configured", model_config=self.config,
                             budget_usd=0.0001, stages=stub_stages(), adapter_factory=lambda r, d: model,
                             sleep=lambda s: None)
        self.assertEqual([p["status"] for p in comic["pages"]], ["failed", "failed"])
        self.assertEqual(model.calls, [])




class BudgetTests(unittest.TestCase):
    def test_rerun_with_a_higher_budget_raises_the_ceiling(self):
        from scholarly_translation.budget.runtime_controls import ControlStore, validate_store_path
        with tempfile.TemporaryDirectory() as tmp:
            store = ControlStore(validate_store_path(Path(tmp) / "controls.sqlite3"), create=True)
            try:
                self.assertEqual(cp._settle_budget(store, "comic-x", 0.5), 0.5)       # no task yet
                store.get_or_create_task("comic-x", cp.MAX_CALLS, 0.5, "v1", 4096)
                self.assertEqual(cp._settle_budget(store, "comic-x", 5.0), 5.0)
                self.assertEqual(store.status("comic-x")["hard_list_usd"], 5.0)
                self.assertEqual(cp._settle_budget(store, "comic-x", 1.0), 5.0)       # never lowered
            finally:
                store.close()


class MirrorTests(unittest.TestCase):
    def test_auto_mirrors_ltr_comics_into_rtl_languages_only(self):
        self.assertTrue(cp.should_mirror("auto", "es", "he"))
        self.assertFalse(cp.should_mirror("auto", "ja", "he"))      # manga already reads right to left
        self.assertFalse(cp.should_mirror("no", "es", "he"))
        self.assertTrue(cp.should_mirror("yes", "ja", "he"))
        self.assertFalse(cp.should_mirror("auto", "en", "he", True))     # a manga already translated into English
        self.assertTrue(cp.should_mirror("auto", "ja", "he", False))
        with self.assertRaises(cp.ComicPipelineError):
            cp.should_mirror("sideways", "es", "he")

    def test_mirror_region(self):
        region = {"bbox": [10, 5, 40, 25], "interior": {"step": 2, "rows": [[6, 8, 44], [8, 9, 43]]}}
        mirrored = records.mirror_region(region, 100)
        self.assertEqual(mirrored["bbox"], [60, 5, 90, 25])
        self.assertEqual(mirrored["interior"]["rows"], [[6, 56, 92], [8, 57, 91]])
        self.assertEqual(region["bbox"], [10, 5, 40, 25])                # source geometry untouched

    def test_render_flips_art_and_keeps_sfx_readable(self):
        image = Image.new("RGB", (100, 50), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle([0, 0, 9, 49], fill=(255, 0, 0))                  # art on the left edge
        draw.rectangle([70, 10, 89, 19], fill=(0, 0, 255))
        draw.rectangle([70, 10, 74, 19], fill=(0, 255, 0))               # sfx lettering, green on its left
        sfx = {"bbox": [70, 10, 90, 20], "layout": {"style": "subtitle"}}
        drawn = []
        stages = SimpleNamespace(render_page=lambda img, regions: drawn.extend(regions) or img)
        out = cp._render(stages, image, [sfx], True)
        self.assertEqual(out.getpixel((95, 25)), (255, 0, 0))            # art mirrored to the right edge
        self.assertEqual(out.getpixel((11, 15)), (0, 255, 0))            # sfx patch at its mirrored place, unflipped
        self.assertEqual(drawn[0]["bbox"], [10, 10, 30, 20])
        self.assertEqual(image.getpixel((5, 25)), (255, 0, 0))           # input untouched

class SeparateRegionsTests(unittest.TestCase):
    def region(self, bbox, rows):
        return {"bbox": bbox, "interior": {"step": 2, "rows": rows} if rows else None}

    def test_touching_balloons_do_not_share_space(self):
        left = self.region([100, 100, 200, 140], [[y, 60, 400] for y in range(80, 170, 2)])
        right = self.region([260, 120, 380, 160], [[y, 60, 400] for y in range(100, 190, 2)])
        above = self.region([120, 40, 180, 60], None)
        cp.separate_regions([left, right, above])
        for y, x0, x1 in left["interior"]["rows"]:
            if 116 <= y < 164:                   # level with the right balloon's lettering: cut short of it
                self.assertLessEqual(x1, 256)
            self.assertFalse(36 <= y < 64)       # rows level with the lettering above are dropped
        for y, x0, x1 in right["interior"]["rows"]:
            if 96 <= y < 144:
                self.assertGreaterEqual(x0, 204)
        self.assertTrue(any(100 <= y < 140 for y, _, _ in left["interior"]["rows"]))
        self.assertIsNone(above["interior"])

if __name__ == "__main__":
    unittest.main()


class RecognizerAndPlacementTests(unittest.TestCase):
    def test_recognizer_role_in_configuration(self):
        configuration = cp.catalogue_configuration("openai:gpt-6-luna:medium", None, "openai:gpt-6.1-sol:high")
        self.assertEqual(configuration.models["comic_recognizer"].model, "gpt-6.1-sol")
        self.assertEqual(configuration.models["translator"].model, "gpt-6-luna")

    def test_parse_placement(self):
        from scholarly_translation.comics import model as cm
        good = json.dumps({"regions": [{"number": 1, "ok": True}, {"number": 2, "ok": False, "box": [1, 2, 30, 40]}]})
        self.assertEqual(cm.parse_placement(good, [1, 2]), {1: None, 2: [1, 2, 30, 40]})
        for bad in (json.dumps({"regions": [{"number": 1, "ok": True}]}),
                    json.dumps({"regions": [{"number": 1, "ok": False}, {"number": 2, "ok": True}]}),
                    json.dumps({"regions": [{"number": 1, "ok": "yes"}, {"number": 2, "ok": True}]})):
            with self.assertRaises(cm.ComicModelError):
                cm.parse_placement(bad, [1, 2])


    def test_moved_region_takes_its_new_words(self):
        old = {"bbox": [10, 10, 60, 30], "words": [[10, 10, 60, 30]], "source_box": [10, 10, 60, 30], "order": 1,
               "source_text": "HI", "warnings": []}
        page = {"regions": [old], "warnings": []}
        moved = dict(stub_stages().snap_region(None, [100, 100, 150, 120]), words=[[100, 100, 150, 120]])
        ctx = SimpleNamespace(recognizer_role="r", call=lambda *a, **k: {1: [500, 500, 750, 600]})
        with mock.patch.object(cp.comic_model, "placement_prompt", lambda *a: "p"):
            cp.check_placement(ctx, SimpleNamespace(snap_region=lambda image, box: moved), page,
                               Image.new("RGB", (200, 200)), {})
        self.assertEqual(old["words"], [[100, 100, 150, 120]])
        self.assertEqual(old["source_box"], [100, 100, 150, 120])
        self.assertEqual(old["warnings"], ["placement_fixed"])


class RecognizerFallbackTests(unittest.TestCase):
    def test_failing_recognizer_falls_back_to_the_translator(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "in"
            src.mkdir()
            make_page(0.5).image.save(src / "p1.png")
            config = root / "config.json"
            data = json.loads(json.dumps(CONFIG))
            data["models"]["comic_recognizer"] = dict(data["models"]["translator"], model="fake-sol")
            config.write_text(json.dumps(data), encoding="utf-8")
            calls = []
            good = FakeConfigured()

            class Adapter:
                def generate(self, prompt, model):
                    calls.append(model)
                    if model == "fake-sol":
                        return TextGenerationResult("failed_transport", None, None, model, 0.0, error="APIError")
                    return good.generate(prompt, model)
            comic = cp.run_comic(src, root / "out", "en", "he", model="configured", model_config=str(config),
                                 budget_usd=5.0, stages=stub_stages(), adapter_factory=lambda r, d: Adapter(),
                                 sleep=lambda s: None, review=False)
        self.assertEqual(comic["pages"][0]["status"], "rendered")
        self.assertEqual(calls[:2], ["fake-sol", "fake-sol"])
        self.assertNotIn("fake-sol", calls[2:])


class KeepOriginalTests(unittest.TestCase):
    def test_parse_footnote_only_for_scene_lettering(self):
        from scholarly_translation.comics import model as cm
        text = json.dumps({"translations": [{"id": "a", "text": "מועדון האוהדים הסובלים", "note": "", "footnote": True},
                                            {"id": "b", "text": "שלום לך", "note": "", "footnote": True}],
                           "notebook": {}, "summary": ""}, ensure_ascii=False)
        parsed = cm.parse_translation(text, ["a", "b"], "he", {"a": "sign", "b": "speech"})
        self.assertEqual([t["footnote"] for t in parsed["translations"]], [True, False])

    def test_footnotes_in_the_bottom_margin(self):
        from scholarly_translation.core import target_languages
        image = Image.new("RGB", (400, 600), "white")
        ImageDraw.Draw(image).rectangle([20, 20, 380, 520], fill=(120, 120, 120))   # the art; margin below
        region = self.region([300, 100, 360, 130])
        region["translation"]["footnote"] = True
        region["translation"]["text"] = "מועדון האוהדים"
        cp.draw_footnotes(image, [(region, region)], target_languages.load("he"))
        dark_in_margin = sum(1 for x in range(0, 400) for y in range(525, 600) if image.getpixel((x, y))[0] < 100)
        self.assertGreater(dark_in_margin, 20)                              # the note is in the margin
        self.assertEqual(image.getpixel((200, 300)), (120, 120, 120))       # the art untouched

    def region(self, bbox):
        return {"region_id": "p001-r01", "kind": "sign", "bbox": bbox, "source_text": "BAR", "warnings": [],
                "translation": {"text": "בר", "status": "ok", "note": "", "keep_original": True},
                "layout": {"style": "box", "lines": [], "overflow": False, "box": bbox, "font_size": 12}}


class ComicPageTests(unittest.TestCase):
    def test_only_comic_pages_are_mirrored(self):
        def page(panels, *regions):
            return {"panels": [{"panel": i + 1, "description": ""} for i in range(panels)],
                    "regions": [{"kind": k, "source_text": t} for k, t in regions]}
        self.assertFalse(cp.is_comic_page(page(1, ("other", "Edicions de Ponent"))))         # credits
        self.assertFalse(cp.is_comic_page(page(1, ("narration", "A man on a staircase"))))   # cover
        self.assertFalse(cp.is_comic_page(page(2, ("narration", "x" * 900), ("speech", "Hola"))))   # prose
        self.assertTrue(cp.is_comic_page(page(4)))                                            # silent panels
        self.assertTrue(cp.is_comic_page(page(1, ("speech", "Hola"), ("sfx", "BOOM"))))     # splash page
