import tempfile
import unittest
import subprocess
from types import SimpleNamespace
from unittest.mock import patch
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from scholarly_translation.sources import scanned_ocr
from scholarly_translation.sources.ocr import (_ocr_page, _parse_tsv, _read_drop_caps, _reconstruct_text_and_spans,
                                                _stands_alone)
from scholarly_translation.sources.pdf_extract import extract_pdf
from scholarly_translation.sources.scanned_ocr import ScannedOcrError

from ocr_fixture import (
    SENTINEL_WORD,
    build_digital_plus_image_fixture,
    build_image_only_fixture,
    build_multi_page_mixed_fixture,
    run_ocr_with,
    write_fake_tesseract,
)

FONT = Path(scanned_ocr.__file__).resolve().parents[1] / "assets" / "fonts" / "notosans" / "NotoSans-Regular.ttf"
REAL_TESSERACT_PATH = "C:/Program Files/Tesseract-OCR/tesseract.exe"
VALID_TSV = (
    "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
    "5\t1\t1\t1\t1\t1\t10\t20\t50\t15\t95.5\tHello\n"
    "5\t1\t1\t1\t1\t2\t70\t20\t50\t15\t88.0\tWorld\n"
    "5\t1\t1\t1\t2\t1\t10\t50\t50\t15\t80.0\tSecond\n"
)


class ParseTsvTests(unittest.TestCase):
    def test_nonfinite_negative_and_outside_image_coordinates(self):
        for coordinate in ("nan", "inf", "-1"):
            with self.assertRaises(ValueError):
                _parse_tsv(VALID_TSV.replace("\t10\t20\t", "\t" + coordinate + "\t20\t"))
        with self.assertRaises(ValueError):
            _reconstruct_text_and_spans(_parse_tsv(VALID_TSV), 600, 800, 20, 20)
    def test_parses_word_level_rows_only(self):
        words = _parse_tsv(VALID_TSV)
        self.assertEqual([w["text"] for w in words], ["Hello", "World", "Second"])

    def test_rejects_out_of_range_confidence(self):
        bad = VALID_TSV.replace("95.5", "150.0")
        with self.assertRaises(ValueError):
            _parse_tsv(bad)

    def test_rejects_malformed_header(self):
        with self.assertRaises(ValueError):
            _parse_tsv("not\ta\tvalid\theader\n")

    def test_rejects_malformed_row(self):
        with self.assertRaises(ValueError):
            _parse_tsv(VALID_TSV + "5\t1\t1\n")

    def test_empty_output_raises(self):
        with self.assertRaises(ValueError):
            _parse_tsv("")


class ReconstructionTests(unittest.TestCase):
    def test_line_breaks_from_block_par_line_ids_and_exact_offsets(self):
        words = _parse_tsv(VALID_TSV)
        text, records = _reconstruct_text_and_spans(words, 600.0, 800.0, 900, 1200)
        self.assertEqual(text, "Hello World\nSecond")
        for record in records:
            self.assertEqual(text[record["source_char_start"]:record["source_char_end"]], record["text"])
            x0, top, x1, bottom = record["pdf_bbox"]
            self.assertGreaterEqual(x0, 0)
            self.assertGreaterEqual(top, 0)
            self.assertLessEqual(x1, 600.0)
            self.assertLessEqual(bottom, 800.0)


class SelectionTests(unittest.TestCase):
    def test_unsupported_language_raises_before_work(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = tmp_path / "mixed.pdf"
            build_digital_plus_image_fixture(pdf_path)
            document = extract_pdf(pdf_path, language="de")
            with self.assertRaises(ScannedOcrError):
                run_ocr_with("unused", pdf_path, document, tmp_path / "out")
            self.assertFalse((tmp_path / "out").exists())

    def test_digital_page_is_skipped_and_image_page_is_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = tmp_path / "mixed.pdf"
            build_digital_plus_image_fixture(pdf_path)
            document = extract_pdf(pdf_path, language="en")
            engine = write_fake_tesseract(tmp_path, "success")
            bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            self.assertEqual(bundle["stage"], "local-ocr@1")
            self.assertEqual(bundle["document_id"], document.document_id)
            self.assertEqual([p["page_number"] for p in bundle["skipped_pages"]], [1])
            self.assertEqual(bundle["skipped_pages"][0]["reason"], "digital_text_available")
            self.assertEqual([p["page_number"] for p in bundle["pages"]], [2])
            self.assertFalse(bundle["pages"][0]["forced_page_review"])


class FakeEngineOutcomeTests(unittest.TestCase):
    def _single_image_document(self, tmp_path: Path):
        pdf_path = tmp_path / "image.pdf"
        build_image_only_fixture(pdf_path)
        document = extract_pdf(pdf_path, language="en")
        return pdf_path, document

    def test_success_produces_words_and_needs_human_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            engine = write_fake_tesseract(tmp_path, "success")
            bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            page = bundle["pages"][0]
            self.assertEqual(page["status"], "needs_human")
            self.assertFalse(page["eligible_for_translation"])
            self.assertIn("ocr_unreviewed", page["warnings"])
            self.assertEqual(page["transcription"], "Hello World\nSecond")
            self.assertEqual(len(page["words"]), 3)
            self.assertIsNone(page["error"])
            self.assertTrue(Path(tmp_path / "out" / "ocr" / "ocr-page-1.png").exists())

    def test_low_confidence_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            engine = write_fake_tesseract(tmp_path, "low_confidence")
            bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            self.assertIn("low_confidence", bundle["pages"][0]["warnings"])

    def test_failure_needs_human_without_private_stderr_leak(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            engine = write_fake_tesseract(tmp_path, "failure")
            bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            page = bundle["pages"][0]
            self.assertEqual(page["status"], "needs_human")
            self.assertEqual(page["transcription"], "")
            self.assertEqual(page["error"]["code"], "engine_error")
            self.assertNotIn("PRIVATE", page["error"]["message"])
            self.assertNotIn("/secret/dir", page["error"]["message"])
            self.assertTrue(Path(tmp_path / "out" / "ocr" / "ocr-page-1.png").exists())

    def test_timeout_needs_human(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            engine = write_fake_tesseract(tmp_path, "timeout")
            with patch("scholarly_translation.sources.ocr._run_tesseract_tsv",
                       side_effect=subprocess.TimeoutExpired("fixture", 1)):
                bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            page = bundle["pages"][0]
            self.assertEqual(page["error"]["code"], "timeout")

    def test_malformed_output_needs_human(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            engine = write_fake_tesseract(tmp_path, "malformed")
            bundle = run_ocr_with(engine, pdf_path, document, tmp_path / "out")
            page = bundle["pages"][0]
            self.assertEqual(page["error"]["code"], "malformed_output")

    def test_engine_unavailable_needs_human(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path, document = self._single_image_document(tmp_path)
            bundle = run_ocr_with(tmp_path / "does-not-exist.exe", pdf_path, document, tmp_path / "out")
            page = bundle["pages"][0]
            self.assertEqual(page["error"]["code"], "engine_unavailable")


@unittest.skipUnless(scanned_ocr.find_tesseract(), "no Tesseract engine")
class DropCapTests(unittest.TestCase):
    """A page whose first paragraph opens with an enlarged letter, read by the real engine."""
    TEXT = ("man may live a long time in a town and never learn", "the name of the street behind his own house.",
            "This happened to my uncle, who walked to the harbour", "each morning and returned by the same road.")

    def read(self, letter, first, framed=False):
        page = Image.new("L", (1700, 1100), 240)
        draw = ImageDraw.Draw(page)
        font = ImageFont.truetype(str(FONT), 40)
        for row, line in enumerate((first + self.TEXT[0][3:],) + self.TEXT[1:]):
            draw.text((200 if row > 1 else 300, 300 + 58 * row), line, font=font, fill=20)
        if letter:
            draw.text((200, 312), letter, font=ImageFont.truetype(str(FONT), 125), fill=20, anchor="lt")
        if framed:
            draw.line((210, 280, 210, 410, 1400, 410), fill=20, width=5)
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "page.pdf"
            page.save(pdf, resolution=200)
            engine = scanned_ocr.find_tesseract()
            result = _ocr_page(pdf, SimpleNamespace(page_id="p", page_number=1, width=612, height=396), "eng",
                               engine, scanned_ocr.tessdata_for("en", engine), 60, Path(tmp), False)
        self.assertEqual([result["transcription"][w["source_char_start"]:w["source_char_end"]] for w in result["words"]],
                         [w["text"] for w in result["words"]])
        return result["transcription"].splitlines()

    def test_the_letter_joins_its_word(self):
        self.assertEqual(self.read("T", "he man")[:2], ["The man" + self.TEXT[0][3:], self.TEXT[1]])
        self.assertEqual(self.read("A", "man")[0], "A " + self.TEXT[0])

    def test_a_letter_that_is_a_word_keeps_its_space(self):
        page = [{"text": word} for word in "the only man over there".split()]
        for letter, rest, alone in (("A", "man", True), ("I", "was", True), ("A", "gain", False), ("A", "lthough", False),
                                    ("O", "ver", False), ("O", "nly", False), ("A", "vant", False), ("T", "he", False)):
            self.assertEqual(_stands_alone(letter, rest, page), alone, letter + rest)

    def test_a_letter_without_a_place_changes_nothing(self):
        words = [{"text": "man"}]
        with tempfile.TemporaryDirectory() as tmp, \
                patch("scholarly_translation.sources.ocr._find_drop_caps", return_value=([[40, 40, 80, 90]], 20)):
            Image.new("RGB", (200, 200), "white").save(Path(tmp) / "p.png")
            far = {"text": "man", "block_num": 1, "par_num": 1, "line_num": 1, "pixel_bbox": [150.0, 150.0, 190.0, 170.0]}
            read = lambda path, *options: [{"text": "A", "confidence": 90.0}] if options else [far]
            self.assertIs(_read_drop_caps(words, Path(tmp) / "p.png", read), words)

    def test_no_letter_is_made_of_a_frame(self):
        self.assertIn(self.TEXT[0], self.read("", "man", framed=True))


@unittest.skipUnless(Path(REAL_TESSERACT_PATH).is_file(), "local Tesseract engine not installed")
class RealEngineTests(unittest.TestCase):
    @unittest.skipUnless(Path("cache/ocr/tessdata/eng.traineddata").is_file(), "optional best weights not installed")
    def test_standalone_language_directory_produces_tsv_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            pdf = folder / "standalone.pdf"
            build_image_only_fixture(pdf)
            doc = extract_pdf(pdf, "en")
            before = doc.to_dict()
            with patch.object(scanned_ocr, "tessdata_for", return_value="cache/ocr/tessdata"):
                bundle = run_ocr_with(REAL_TESSERACT_PATH, pdf, doc, folder / "out")
            page = bundle["pages"][0]
            self.assertIsNone(page["error"])
            self.assertIn(SENTINEL_WORD, page["transcription"])
            self.assertTrue(bundle["model_file_hash"])
            self.assertEqual(doc.to_dict(), before)
            self.assertFalse(page["eligible_for_translation"])

    def test_clear_page_recognized_blurred_page_stays_needs_human(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = tmp_path / "mixed.pdf"
            build_multi_page_mixed_fixture(pdf_path)
            document = extract_pdf(pdf_path, language="en")
            for page in document.pages:
                self.assertEqual(page.source_text, "")
            bundle = run_ocr_with(REAL_TESSERACT_PATH, pdf_path, document, tmp_path / "out")
            clear_page = bundle["pages"][0]
            self.assertIn(SENTINEL_WORD, clear_page["transcription"])
            self.assertEqual(clear_page["status"], "needs_human")
            blurred_page = bundle["pages"][1]
            self.assertEqual(blurred_page["status"], "needs_human")


if __name__ == "__main__":
    unittest.main()
