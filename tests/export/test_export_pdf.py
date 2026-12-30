import io
import tempfile
import unittest
from pathlib import Path

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

import pdfplumber

from scholarly_translation.export.common import ExportError, reorder_bidi_line
from scholarly_translation.export.pdf import export_pdf
from scholarly_translation.sources.pdf_extract import extract_pdf
from scholarly_translation.core.segmentation import build_structure
from scholarly_translation.core.source_reading import build_readings


def _human_decision(candidate, reason="verified against page image"):
    return {
        "origin": candidate["origin"], "candidate_hash": candidate["candidate_hash"],
        "actor": "reviewer@example.org", "actor_kind": "human", "reason": reason,
    }


def _resolve_all_pages(document):
    readings = build_readings(document)
    decisions = {}
    for page in document.pages:
        reading = next(r for r in readings if r["page_id"] == page.page_id)
        candidate = next(c for c in reading["alternatives"] if c["origin"] == "digital")
        decisions[page.page_id] = _human_decision(candidate)
    return decisions


def _draw_lines(path, lines, pagesize=LETTER):
    c = canvas.Canvas(str(path), pagesize=pagesize)
    width, height = pagesize
    c.setFont("Helvetica", 12)
    y = height - 100
    for line in lines:
        c.drawString(72, y, line)
        y -= 20
    c.showPage()
    c.save()


def _build_structure_from_lines(path, lines, **unit_policy_kwargs):
    _draw_lines(path, lines)
    document = extract_pdf(path, language="en")
    decisions = _resolve_all_pages(document)
    return build_structure(document, decisions=decisions, **unit_policy_kwargs)


def _hebrew_translations(structure, text="טקסט מתורגם לעברית", approved=True):
    return {u["unit_id"]: {"text": f"{text} {i}", "approved": approved}
            for i, u in enumerate(structure["units"])}


class BidiReorderTests(unittest.TestCase):
    def test_pure_hebrew_word_is_character_reversed(self):
        self.assertEqual(reorder_bidi_line("שלום"), "".join(reversed("שלום")))

    def test_numbered_list_marker_keeps_its_number_whole(self):
        visual = reorder_bidi_line("12. פריט ראשון")
        # the number itself is never reversed; its period takes the right-to-left
        # paragraph direction (UAX #9), so it is drawn to the left of the number
        self.assertTrue(visual.endswith(" .12"))
        self.assertNotIn("21", visual)

    def test_brackets_are_mirrored_when_fully_inside_hebrew_text(self):
        visual = reorder_bidi_line("(ראה הערה)")
        self.assertTrue(visual.startswith("("))
        self.assertTrue(visual.endswith(")"))

    def test_latin_citation_island_is_not_reversed_or_mirrored(self):
        visual = reorder_bidi_line("ראו (Smith, 2020) למידע נוסף")
        self.assertIn("(Smith, 2020)", visual)

    def test_empty_and_plain_ascii_text_are_unaffected(self):
        self.assertEqual(reorder_bidi_line(""), "")
        self.assertEqual(reorder_bidi_line("plain english text"), "plain english text")


class PdfExportStructureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "fixture.pdf"

    def test_heading_hierarchy_paragraph_and_formula_are_rendered_and_traceable(self):
        structure = _build_structure_from_lines(self.path, [
            "Chapter One",
            "A short paragraph body sentence here.",
            "E = m * c^2",
        ])
        kinds = {n["kind"] for n in structure["nodes"]}
        self.assertIn("chapter", kinds)
        self.assertIn("paragraph", kinds)
        self.assertIn("formula", kinds)

        translations = _hebrew_translations(structure)
        result = export_pdf(structure, translations)
        self.assertTrue(result.content.startswith(b"%PDF"))
        self.assertEqual(len(result.manifest), len(structure["units"]))

        node_ids_by_unit = {link["unit_id"]: link["node_ids"] for link in structure["unit_node_links"]}
        for entry in result.manifest:
            self.assertEqual(entry["node_ids"], node_ids_by_unit[entry["unit_id"]])
            self.assertIn(entry["unit_id"], translations)

    def test_footnote_note_kind_is_rendered_distinctly_and_recorded(self):
        structure = _build_structure_from_lines(self.path, [
            "Body paragraph referencing a note.",
            "[1] A footnote using the bracketed-number form.",
        ])
        self.assertIn("note", {n["kind"] for n in structure["nodes"]})
        translations = _hebrew_translations(structure)
        result = export_pdf(structure, translations)
        # No mark for "[1]" in the body: the note stays where it stood (ARTICLE-NOTES).
        self.assertTrue(any(lim["kind"] == "note_without_mark" for lim in result.limitations))
        note_entries = [m for m in result.manifest if m["kind"] == "note"]
        self.assertEqual(len(note_entries), 1)
        self.assertTrue(note_entries[0]["rendered"])

    def test_a_word_wider_than_the_line_is_broken_and_its_note_stays(self):
        structure = _build_structure_from_lines(self.path, ["A single short paragraph sentence."])
        url = "https://example.org/" + "abcdefghij" * 20
        result = export_pdf(structure, {structure["units"][0]["unit_id"]: {"text": f"ראו {url} כאן"}})
        with pdfplumber.open(io.BytesIO(result.content)) as pdf:
            page = pdf.pages[0]
            self.assertTrue(all(0 <= ch["x0"] and ch["x1"] <= page.width for ch in page.chars))
            self.assertEqual(sum(ch["text"] in "abcdefghij" for ch in page.chars),
                             sum(ch in "abcdefghij" for ch in url))

    def test_marks_follow_their_words_past_a_broken_word(self):
        from scholarly_translation.export.common import resolve_hebrew_font
        from scholarly_translation.export.pdf import _PdfWriter
        writer = _PdfWriter(*resolve_hebrew_font("david-libre")[:2])
        placed = []
        writer._place_notes = lambda lines, _height: placed.append((lines[0][0][0], writer.y))
        writer.draw_text_block("paragraph", "x" * 400 + "[^1] " + "word " * 40 + "end[^2]", None,
                               {"1": "first", "2": "second"})
        self.assertEqual([label for label, _ in placed], ["1", "2"])
        self.assertGreater(placed[0][1], placed[1][1])      # on their own lines, in order

    def test_characters_without_a_glyph_are_recorded(self):
        structure = _build_structure_from_lines(self.path, ["A single short paragraph sentence."])
        unit_id = structure["units"][0]["unit_id"]
        result = export_pdf(structure, {unit_id: {"text": "המילה 漢字 כאן"}}, font_id="david-libre")
        missing = [lim for lim in result.limitations if lim["kind"] == "missing_glyphs"]
        self.assertEqual([lim["characters"] for lim in missing], [2])
        clean = export_pdf(structure, {unit_id: {"text": "הכול כאן ∑ α"}}, font_id="david-libre")
        self.assertNotIn("missing_glyphs", [lim["kind"] for lim in clean.limitations])

    def test_multipage_generation_and_readable_reflow(self):
        lines = ["Chapter One"] + [f"This is distinct sentence number {i} in the body." for i in range(30)]
        structure = _build_structure_from_lines(self.path, lines, unit_policy={"max_unit_words": 4})
        long_hebrew = ("זהו משפט מתורגם לעברית שחוזר על עצמו כדי לבדוק גלישת שורות ודפים "
                       "באופן קריא וברור. ") * 2
        translations = {u["unit_id"]: {"text": long_hebrew, "approved": True} for u in structure["units"]}
        result = export_pdf(structure, translations, title="כותרת המסמך")

        out_path = Path(self.tmp.name) / "out.pdf"
        out_path.write_bytes(result.content)
        with pdfplumber.open(out_path) as pdf:
            self.assertGreater(len(pdf.pages), 1)

    def test_rtl_rendering_matches_reorder_function_on_the_physical_page(self):
        structure = _build_structure_from_lines(self.path, ["Introduction line only."])
        unit = structure["units"][0]
        hebrew_text = "שלום עולם זהו טקסט לדוגמה"
        result = export_pdf(structure, {unit["unit_id"]: {"text": hebrew_text, "approved": True}})

        out_path = Path(self.tmp.name) / "rtl.pdf"
        out_path.write_bytes(result.content)
        with pdfplumber.open(out_path) as pdf:
            chars = sorted(pdf.pages[0].chars, key=lambda ch: ch["x0"])
            physical_text = "".join(ch["text"] for ch in chars)
        self.assertIn(reorder_bidi_line(hebrew_text), physical_text)


class PdfExportErrorHandlingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "fixture.pdf"

    def test_invalid_structure_raises_specific_clean_exception(self):
        with self.assertRaises(ExportError) as ctx:
            export_pdf({"not": "a valid structure"}, {})
        self.assertNotIn("Traceback", str(ctx.exception))

    def test_schema1_structure_is_rejected_with_a_clear_message(self):
        with self.assertRaises(ExportError):
            export_pdf({"schema_version": 1}, {})

    def test_malformed_translation_mapping_raises_specific_exception(self):
        structure = _build_structure_from_lines(self.path, ["A single short paragraph sentence."])
        with self.assertRaises(ExportError):
            export_pdf(structure, {"x": "not-a-dict"})
        with self.assertRaises(ExportError):
            export_pdf(structure, {"x": {"text": ""}})

    def test_missing_translation_falls_back_to_source_with_recorded_limitation(self):
        structure = _build_structure_from_lines(self.path, ["A single short paragraph sentence."])
        result = export_pdf(structure, {})
        self.assertTrue(any(lim["kind"] == "missing_translation" for lim in result.limitations))
        self.assertTrue(result.content.startswith(b"%PDF"))
        self.assertTrue(result.manifest[0]["fell_back_to_source"])


class InputFormatDeterminesOutputFormatTests(unittest.TestCase):
    def test_pdf_input_structure_produces_pdf_bytes_by_default(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            path = Path(tmp.name) / "fixture.pdf"
            structure = _build_structure_from_lines(path, ["A single short paragraph sentence."])
            translations = _hebrew_translations(structure)
            result = export_pdf(structure, translations)
            self.assertTrue(result.content.startswith(b"%PDF"))
        finally:
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
