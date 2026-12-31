import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scholarly_translation.sources.pdf_extract import (
    ExtractionError,
    _line_box,
    extract_pdf,
)
from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment

from pdf_fixture import PAGE1_LINES, PAGE2_LINES, build_blank_page_fixture, build_two_page_fixture


def _draw(path, rows, rules=()):
    """One LETTER page: ``rows`` of (x, y from the top, text), ``rules`` of y from the top."""
    from reportlab.pdfgen import canvas
    pdf = canvas.Canvas(str(path), pagesize=(612, 792))
    pdf.setFont("Helvetica", 10)
    for x, top, text in rows:
        pdf.drawString(x, 792 - top, text)
    for top in rules:
        pdf.line(60, 792 - top, 550, 792 - top)
    pdf.save()


class DropCapTests(unittest.TestCase):
    def _texts(self, letter, beside, size=40, down=128):
        from reportlab.pdfgen import canvas
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.pdf"
            pdf = canvas.Canvas(str(path), pagesize=(612, 792))
            pdf.setFont("Helvetica", size)
            pdf.drawString(60, 792 - down, letter)
            pdf.setFont("Helvetica", 11)
            for i, text in enumerate(beside):
                pdf.drawString(62 + pdf.stringWidth(letter, "Helvetica", size), 792 - 104 - 13 * i, text)
            for i, text in enumerate(("under the letter the lines are long", "and a man of the page is named")):
                pdf.drawString(60, 792 - 143 - 13 * i, text)
            pdf.save()
            segments = extract_pdf(path, language="en").pages[0].segments
            return ([s.text for s in segments], [round(s.bbox[0]) for s in segments],
                    max(s.bbox[3] - s.bbox[1] for s in segments))

    def test_an_enlarged_first_letter_opens_its_word(self):
        for letter, first, whole in (("O", "nce upon a time there", "Once upon a time there"),
                                     ("A", "man came to the town", "A man came to the town"),
                                     ("A", "lthough it was late", "Although it was late")):
            for down in (122, 128):                  # extracted alone, or with its line
                texts, lefts, height = self._texts(letter, (first, "second line beside it"), down=down)
                self.assertEqual(texts[:2], [whole, "second line beside it"])
                self.assertEqual(len(set(lefts)), 1)          # no line looks indented
                self.assertLess(height, 15)                   # nor like a heading

    def test_other_single_letters_stay_lines_of_their_own(self):
        self.assertEqual(self._texts("O", ("nce upon a time there",), down=122)[0][0], "O")   # one line beside it
        self.assertEqual(self._texts("B", (), down=122)[0][0], "B")


class TwoColumnPageTests(unittest.TestCase):
    LEFT = [(60, 140 + 14 * i, f"Left column line {i:02} of the running text") for i in range(20)]
    RIGHT = [(320, 140 + 14 * i, f"Right column line {i:02} of the running text") for i in range(20)]
    HEADING = (60, 90, "A heading that runs over the whole width of the page, above both of its columns")

    def _texts(self, rows, rules=()):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.pdf"
            _draw(path, rows, rules)
            return [s.text for s in extract_pdf(path, language="en").pages[0].segments]

    def test_columns_are_read_one_after_the_other(self):
        rows = [self.HEADING, *self.LEFT, *self.RIGHT, (300, 740, "17")]
        self.assertEqual(self._texts(rows), [text for _, _, text in rows])
        lowered = [(x, top + 5, text) for x, top, text in self.RIGHT]       # baselines that differ
        rows = [self.HEADING, *self.LEFT, *lowered, (300, 740, "17")]
        self.assertEqual(self._texts(rows), [text for _, _, text in rows])

    def test_other_pages_stay_as_extracted(self):
        def joined(rows):
            by_top = {}
            for _, top, text in rows:
                by_top.setdefault(top, []).append(text)
            return [" ".join(texts) for _, texts in sorted(by_top.items())]
        cases = {
            "one column": [(60, 100 + 14 * i, f"Line {i} of a single column that fills the whole page width "
                                              "with words, as in most books") for i in range(30)],
            "table cells": [(x, 100 + 14 * i, f"cell {i}") for i in range(30) for x in (60, 200, 340, 480)],
            "contents": [row for i in range(30) for row in ((60, 100 + 14 * i, f"Chapter {i} and its rather long title"),
                                                            (520, 100 + 14 * i, str(i)))],
            "short page": self.LEFT[:6] + self.RIGHT[:6],
        }
        for name, rows in cases.items():
            with self.subTest(name):
                self.assertEqual(self._texts(rows), joined(rows))
        rows = self.LEFT + self.RIGHT
        self.assertEqual(self._texts(rows, rules=[130 + 28 * i for i in range(11)]), joined(rows))      # ruled table

    def test_the_second_column_keeps_its_own_paragraphs(self):
        from scholarly_translation.translate.document_draft import structure_from_document
        rows = self.LEFT + self.RIGHT
        rows[-5] = (320, rows[-5][1], "It ends here.")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.pdf"
            _draw(path, rows)
            nodes = structure_from_document(extract_pdf(path, language="en"))["nodes"]
        self.assertEqual([n["text"].split("\n")[0] for n in nodes], [rows[0][2], rows[20][2], rows[-4][2]])


class ExtractPdfTests(unittest.TestCase):
    def test_each_page_is_released_before_the_next_is_read(self):
        from pdfplumber.page import Page as PdfPage
        from scholarly_translation.sources import pdf_extract
        events, read = [], pdf_extract._extract_page_lines
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(PdfPage, "close", lambda page: events.append(("closed", page.page_number))), \
                mock.patch.object(pdf_extract, "_extract_page_lines",
                                  lambda page: events.append(("read", page.page_number)) or read(page)):
            extract_pdf(self._fixture(Path(tmp)), language="en")
        self.assertEqual(events[:4], [("read", 1), ("closed", 1), ("read", 2), ("closed", 2)])

    def test_schema_3_pdf_requires_geometry_and_source_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = extract_pdf(self._fixture(Path(tmp)), language="en").to_dict()
            for field in ("width", "height", "source_text"):
                import copy
                bad = copy.deepcopy(doc)
                bad["pages"][0].pop(field)
                with self.assertRaises(RecordValidationError):
                    Document.from_dict(bad)
            doc["pages"][0]["segments"][0]["bbox"] = None
            with self.assertRaises(RecordValidationError):
                Document.from_dict(doc)

    def test_nonpositive_and_nonfinite_geometry_rejected(self):
        for dim in (0, -1, float("nan"), float("inf"), True):
            with self.assertRaises(RecordValidationError):
                Page("p", "d", 1, width=dim, height=100)

    def test_encrypted_pdf_fails_without_password_disclosure(self):
        from reportlab.pdfgen import canvas
        from reportlab.lib.pdfencrypt import StandardEncryption
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "locked.pdf"
            c = canvas.Canvas(str(path), encrypt=StandardEncryption("PRIVATE_SENTINEL"))
            c.drawString(20, 20, "PRIVATE_DOCUMENT_SENTINEL")
            c.save()
            with self.assertRaises(ExtractionError) as result:
                extract_pdf(path, "en")
            self.assertNotIn("PRIVATE", str(result.exception))

    def _fixture(self, tmp_dir: Path) -> Path:
        path = tmp_dir / "fixture.pdf"
        build_two_page_fixture(path)
        return path

    def test_extract_two_pages_reading_order_and_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = self._fixture(Path(tmp))
            document = extract_pdf(pdf_path, language="en")

            self.assertEqual(document.schema_version, 3)
            self.assertEqual(document.stage_id, "digital-pdf")
            self.assertEqual(document.stage_version, 1)
            self.assertEqual(document.status, "needs_human")
            self.assertIn("layout_unverified", document.warnings)
            self.assertEqual(len(document.pages), 2)

            page1, page2 = document.pages[0], document.pages[1]
            self.assertEqual(page1.page_number, 1)
            self.assertEqual(page2.page_number, 2)

            for line in PAGE1_LINES:
                self.assertIn(line, page1.source_text)
            for line in PAGE2_LINES:
                self.assertIn(line, page2.source_text)

            extracted_order = [s.text for s in page1.segments]
            self.assertEqual(extracted_order, PAGE1_LINES)
            extracted_order2 = [s.text for s in page2.segments]
            self.assertEqual(extracted_order2, PAGE2_LINES)

            # footnote marker/note, citation, number, formula all preserved distinctly
            self.assertIn("* This is a footnote explaining the concept.", page1.source_text)
            self.assertIn("(Smith, 2020)", page1.source_text)
            self.assertIn("42", page1.source_text)
            self.assertIn("E = m * c^2", page1.source_text)

    def test_spans_and_bboxes(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = self._fixture(Path(tmp))
            document = extract_pdf(pdf_path, language="en")
            for page in document.pages:
                self.assertIsNotNone(page.width)
                self.assertIsNotNone(page.height)
                for segment in page.segments:
                    self.assertEqual(
                        page.source_text[segment.source_char_start:segment.source_char_end],
                        segment.text,
                    )
                    self.assertIsNotNone(segment.bbox)
                    x0, top, x1, bottom = segment.bbox
                    self.assertGreaterEqual(x0, 0)
                    self.assertGreaterEqual(top, 0)
                    self.assertLessEqual(x1, page.width)
                    self.assertLessEqual(bottom, page.height)

    def test_stable_ids_on_repeat_and_relocation(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = self._fixture(tmp_path)
            doc1 = extract_pdf(pdf_path, language="en")
            doc2 = extract_pdf(pdf_path, language="en")
            self.assertEqual(doc1.document_id, doc2.document_id)
            self.assertEqual(doc1.pages[0].page_id, doc2.pages[0].page_id)
            self.assertEqual(doc1.pages[0].segments[0].segment_id, doc2.pages[0].segments[0].segment_id)

            relocated_dir = tmp_path / "elsewhere"
            relocated_dir.mkdir()
            relocated_path = relocated_dir / "same-bytes.pdf"
            relocated_path.write_bytes(pdf_path.read_bytes())
            doc3 = extract_pdf(relocated_path, language="en")
            self.assertEqual(doc1.document_id, doc3.document_id)

    def test_ids_change_with_bytes_or_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = self._fixture(tmp_path)
            doc1 = extract_pdf(pdf_path, language="en", document_version=1)
            doc_v2 = extract_pdf(pdf_path, language="en", document_version=2)
            self.assertNotEqual(doc1.document_id, doc_v2.document_id)

            other_path = tmp_path / "other.pdf"
            build_blank_page_fixture(other_path)
            doc_other = extract_pdf(other_path, language="en")
            self.assertNotEqual(doc1.document_id, doc_other.document_id)

    def test_measured_hash_matches_file(self):
        import hashlib

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = self._fixture(Path(tmp))
            document = extract_pdf(pdf_path, language="en")
            expected = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
            self.assertEqual(document.input_hash, expected)

    def test_blank_page_flagged_needs_ocr(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "blank.pdf"
            build_blank_page_fixture(path)
            document = extract_pdf(path, language="en")
            self.assertEqual(len(document.pages), 1)
            page = document.pages[0]
            self.assertEqual(page.segments, [])
            self.assertEqual(page.source_text, "")
            self.assertIn("page_1_empty_needs_ocr", document.warnings)

    def test_persist_and_reload_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            pdf_path = self._fixture(tmp_path)
            document = extract_pdf(pdf_path, language="en")
            reloaded = Document.from_dict(json.loads(json.dumps(document.to_dict())))
            self.assertEqual(reloaded.document_id, document.document_id)
            self.assertEqual(reloaded.pages[0].source_text, document.pages[0].source_text)
            self.assertEqual(reloaded.pages[0].segments[0].bbox, document.pages[0].segments[0].bbox)

    def test_legacy_schema_1_and_2_still_readable(self):
        legacy1 = {
            "schema_version": 1,
            "document_id": "doc-legacy1",
            "document_version": 1,
            "language": "en",
            "source_kind": "synthetic",
            "source_uri": "file:///legacy1.txt",
            "pages": [],
        }
        doc1 = Document.from_dict(legacy1)
        self.assertEqual(doc1.input_hash, "unknown")

        legacy2 = {
            "schema_version": 2,
            "document_id": "doc-legacy2",
            "document_version": 1,
            "language": "en",
            "source_kind": "synthetic",
            "source_uri": "file:///legacy2.txt",
            "pages": [],
            "stage_id": "legacy-import",
            "stage_version": 1,
            "input_hash": "a" * 64,
            "status": "unreviewed",
            "warnings": [],
        }
        doc2 = Document.from_dict(legacy2)
        self.assertEqual(doc2.schema_version, 2)

    def test_missing_pdf_raises_extraction_error(self):
        with self.assertRaises(ExtractionError):
            extract_pdf("/nonexistent/path/does-not-exist.pdf", language="en")

    def test_empty_file_raises_extraction_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.pdf"
            path.write_bytes(b"")
            with self.assertRaises(ExtractionError):
                extract_pdf(path, language="en")

    def test_corrupt_pdf_raises_extraction_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corrupt.pdf"
            path.write_bytes(b"not a real pdf file" * 10)
            with self.assertRaises(ExtractionError):
                extract_pdf(path, language="en")

    def test_invalid_bbox_raises_record_validation_error(self):
        with self.assertRaises(RecordValidationError):
            Segment(
                segment_id="seg-1",
                page_id="page-1",
                order=1,
                text="hi",
                source_char_start=0,
                source_char_end=2,
                bbox=(10.0, 0.0, 5.0, 20.0),
            )

    def test_bbox_out_of_page_bounds_raises_record_validation_error(self):
        segment = Segment(
            segment_id="seg-1",
            page_id="page-1",
            order=1,
            text="hi",
            source_char_start=0,
            source_char_end=2,
            bbox=(0.0, 0.0, 5000.0, 20.0),
        )
        with self.assertRaises(RecordValidationError):
            Page(
                page_id="page-1",
                document_id="doc-1",
                page_number=1,
                segments=[segment],
                width=100.0,
                height=100.0,
                source_text="hi",
            )

    def test_degenerate_line_boxes_become_valid_page_evidence(self):
        # An unmapped glyph ("(cid:91)") came back with x0 == x1 and rejected a whole paper.
        cases = [
            {"x0": 311.37, "top": 145.94, "x1": 311.37, "bottom": 154.91},
            {"x0": 612.0, "top": 10.0, "x1": 612.0, "bottom": 20.0},
            {"x0": -3.0, "top": 50.0, "x1": 40.0, "bottom": 50.0},
            {"x0": 600.0, "top": 780.0, "x1": 640.0, "bottom": 800.0},
        ]
        for line in cases:
            x0, top, x1, bottom = _line_box(line, 612.0, 792.0)
            self.assertTrue(0 <= x0 < x1 <= 612.0 and 0 <= top < bottom <= 792.0, (line, x0, top, x1, bottom))
        self.assertEqual(_line_box({"x0": 72.0, "top": 90.0, "x1": 300.0, "bottom": 102.0}, 612.0, 792.0),
                         (72.0, 90.0, 300.0, 102.0))


if __name__ == "__main__":
    unittest.main()
