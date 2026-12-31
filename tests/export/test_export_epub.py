import io
import json
import re
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from scholarly_translation.sources.epub_extract import extract_epub
from scholarly_translation.export.common import ExportError
from scholarly_translation.export import epub
from scholarly_translation.export.epub import (
    export_epub, export_epub_from_document_structure, extract_epub_structure,
)
from scholarly_translation.core.segmentation import build_structure
from scholarly_translation.core.source_reading import build_readings


def make_epub(path, extra_files=None):
    """A small, deterministic EPUB fixture mirroring the real structure
    this exporter must handle: two spine chapters, a stylesheet, an image,
    a heading/paragraph/list/blockquote mix, an internal cross-chapter
    link, an external link, and a figure with an untranslatable image."""
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("mimetype", "application/epub+zip")
        archive.writestr(
            "META-INF/container.xml",
            '<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
            '<rootfiles><rootfile full-path="OEBPS/package.opf"/></rootfiles></container>',
        )
        archive.writestr(
            "OEBPS/package.opf",
            '<package xmlns="http://www.idpf.org/2007/opf">'
            '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
            "<dc:title>Original Title</dc:title><dc:language>en</dc:language>"
            "</metadata>"
            '<manifest>'
            '<item id="c0" href="chapter0.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="c1" href="chapter1.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="css" href="style.css" media-type="text/css"/>'
            '<item id="img1" href="image1.png" media-type="image/png"/>'
            "</manifest>"
            '<spine><itemref idref="c0"/><itemref idref="c1"/></spine>'
            "</package>",
        )
        archive.writestr("OEBPS/style.css", "p { color: navy; }")
        archive.writestr("OEBPS/image1.png", b"\x89PNG\r\n\x1a\nFAKE_IMAGE_BYTES")
        archive.writestr(
            "OEBPS/chapter0.xhtml",
            '<?xml version="1.0"?>'
            '<html xmlns="http://www.w3.org/1999/xhtml"><head>'
            '<link rel="stylesheet" href="style.css"/></head><body>'
            '<h1 id="ch0">Chapter Zero</h1>'
            "<p>A plain paragraph with no inline markup.</p>"
            '<p>A paragraph with <a href="chapter1.xhtml#note1">an internal link</a> '
            "inside it.</p>"
            '<p>See <a href="https://example.org">this external site</a> for more.</p>'
            '<div class="figure"><img src="image1.png"/>'
            "<p>Figure caption text.</p></div>"
            "</body></html>",
        )
        archive.writestr(
            "OEBPS/chapter1.xhtml",
            '<?xml version="1.0"?>'
            '<html xmlns="http://www.w3.org/1999/xhtml"><body>'
            "<h2>Chapter One</h2>"
            '<p id="note1">Target paragraph for the internal link.</p>'
            "<ul><li>First item</li><li>Second item</li></ul>"
            "<blockquote>A quoted passage.</blockquote>"
            "</body></html>",
        )
        for name, content in (extra_files or {}).items():
            archive.writestr(name, content)


def _translations_for(structure, prefix="טקסט מתורגם"):
    return {u["unit_id"]: {"text": f"{prefix} {i}", "approved": True}
            for i, u in enumerate(structure["units"])}


class EpubStructureExtractionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "book.epub"
        make_epub(self.path)

    def test_chapter_structure_and_heading_kinds_are_discovered_in_spine_order(self):
        structure = extract_epub_structure(self.path)
        chapters = [n["chapter_path"] for n in structure["nodes"]]
        self.assertEqual(chapters, sorted(chapters, key=lambda p: structure["spine"].index(p)))
        kinds = {n["kind"] for n in structure["nodes"]}
        self.assertEqual(kinds, {"heading", "paragraph", "list", "quotation"})
        self.assertEqual(structure["spine"], ["OEBPS/chapter0.xhtml", "OEBPS/chapter1.xhtml"])

    def test_unit_node_links_are_one_to_one_and_traceable(self):
        structure = extract_epub_structure(self.path)
        node_ids = {n["node_id"] for n in structure["nodes"]}
        unit_ids = {u["unit_id"] for u in structure["units"]}
        self.assertEqual(len(structure["unit_node_links"]), len(unit_ids))
        for link in structure["unit_node_links"]:
            self.assertEqual(len(link["node_ids"]), 1)
            self.assertIn(link["node_ids"][0], node_ids)
            self.assertIn(link["unit_id"], unit_ids)


class EpubExportPreservationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "book.epub"
        make_epub(self.path)
        self.structure = extract_epub_structure(self.path)

    def _rebuild(self, translations=None):
        translations = translations if translations is not None else _translations_for(self.structure)
        result = export_epub(self.path, self.structure, translations)
        return result, zipfile.ZipFile(io.BytesIO(result.content))

    def test_package_is_a_valid_zip_with_resolvable_spine_and_manifest(self):
        result, archive = self._rebuild()
        names = set(archive.namelist())
        self.assertIn("OEBPS/package.opf", names)
        package = ET.fromstring(archive.read("OEBPS/package.opf"))
        href_by_id = {e.get("id"): e.get("href") for e in package.iter()
                      if e.tag.endswith("}item")}
        spine_ids = [e.get("idref") for e in package.iter() if e.tag.endswith("}itemref")]
        for item_id in spine_ids:
            href = href_by_id[item_id]
            self.assertIn(f"OEBPS/{href}", names)

    def test_css_is_retained_byte_identical_and_still_linked(self):
        result, archive = self._rebuild()
        self.assertEqual(archive.read("OEBPS/style.css"), b"p { color: navy; }")
        chapter0 = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
        self.assertIn('href="style.css"', chapter0)

    def test_image_bytes_are_retained_byte_identical(self):
        result, archive = self._rebuild()
        self.assertEqual(archive.read("OEBPS/image1.png"), b"\x89PNG\r\n\x1a\nFAKE_IMAGE_BYTES")

    def test_internal_link_target_and_id_survive_translation(self):
        result, archive = self._rebuild()
        chapter0 = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
        chapter1 = archive.read("OEBPS/chapter1.xhtml").decode("utf-8")
        self.assertIn('href="chapter1.xhtml#note1"', chapter0)
        self.assertIn('id="note1"', chapter1)

    def test_external_link_href_survives_inline_flattening(self):
        result, archive = self._rebuild()
        chapter0 = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
        self.assertIn('href="https://example.org"', chapter0)
        kinds = [lim["kind"] for lim in result.limitations]
        self.assertIn("inline_markup_flattened", kinds)

    def test_hebrew_rtl_semantics_are_added_to_translated_chapters(self):
        result, archive = self._rebuild()
        chapter0 = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
        self.assertIn('dir="rtl"', chapter0)
        self.assertIn('lang="he"', chapter0)
        package = archive.read("OEBPS/package.opf").decode("utf-8")
        self.assertIn("<dc:language>he</dc:language>", package)
        self.assertIn("Original Title", package)  # other metadata preserved

    def test_translated_text_is_substituted_into_existing_block_elements(self):
        translations = _translations_for(self.structure, prefix="תרגום בדיקה")
        result, archive = self._rebuild(translations)
        chapter1 = archive.read("OEBPS/chapter1.xhtml").decode("utf-8")
        self.assertIn("תרגום בדיקה", chapter1)
        self.assertNotIn("Chapter One", chapter1)

    def test_manifest_traces_every_rendered_unit_to_its_node(self):
        result, _archive = self._rebuild()
        node_ids = {n["node_id"] for n in self.structure["nodes"]}
        unit_ids = {u["unit_id"] for u in self.structure["units"]}
        for entry in result.manifest:
            self.assertIn(entry["unit_id"], unit_ids)
            for node_id in entry["node_ids"]:
                self.assertIn(node_id, node_ids)


class EpubGracefulDegradationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "book.epub"
        make_epub(self.path)
        self.structure = extract_epub_structure(self.path)

    def test_block_with_embedded_image_is_left_untranslated_not_dropped(self):
        # An *irregular floating figure*: an <img> nested directly inside a
        # translatable paragraph (not as its own sibling block), which this
        # exporter cannot safely substitute translated text into without
        # risking the image. It must degrade gracefully: keep the original
        # paragraph (with its image) untouched, record a limitation, and
        # never crash the whole export.
        path = Path(self.tmp.name) / "inline.epub"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(
                "META-INF/container.xml",
                '<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                '<rootfiles><rootfile full-path="OEBPS/package.opf"/></rootfiles></container>',
            )
            archive.writestr(
                "OEBPS/package.opf",
                '<package xmlns="http://www.idpf.org/2007/opf">'
                '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
                "<dc:language>en</dc:language></metadata>"
                '<manifest><item id="c0" href="chapter0.xhtml" media-type="application/xhtml+xml"/>'
                '<item id="img1" href="image1.png" media-type="image/png"/></manifest>'
                '<spine><itemref idref="c0"/></spine></package>',
            )
            archive.writestr("OEBPS/image1.png", b"\x89PNG\r\n\x1a\nFAKE_IMAGE_BYTES")
            archive.writestr(
                "OEBPS/chapter0.xhtml",
                '<?xml version="1.0"?><html xmlns="http://www.w3.org/1999/xhtml"><body>'
                '<p>Text with an inline figure <img src="image1.png"/> right inside it.</p>'
                "</body></html>",
            )

        structure = extract_epub_structure(path)
        translations = _translations_for(structure, prefix="לא אמור להופיע")
        result = export_epub(path, structure, translations)
        self.assertTrue(any(lim["kind"] == "media_block_not_translated" for lim in result.limitations))
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            rewritten = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
            self.assertEqual(archive.read("OEBPS/image1.png"), b"\x89PNG\r\n\x1a\nFAKE_IMAGE_BYTES")
        self.assertIn("inline figure", rewritten)
        self.assertNotIn("לא אמור להופיע", rewritten)

    def test_missing_translation_keeps_original_text_and_records_limitation(self):
        translations = _translations_for(self.structure)
        dropped_unit = self.structure["units"][0]["unit_id"]
        del translations[dropped_unit]
        result = export_epub(self.path, self.structure, translations)
        kinds = [lim["kind"] for lim in result.limitations]
        self.assertIn("missing_translation", kinds)


class EpubErrorHandlingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_not_a_zip_file_raises_specific_clean_exception(self):
        path = Path(self.tmp.name) / "broken.epub"
        path.write_bytes(b"this is not a zip archive")
        with self.assertRaises(ExportError) as ctx:
            extract_epub_structure(path)
        self.assertNotIn("Traceback", str(ctx.exception))

    def test_doctype_declaration_is_rejected(self):
        path = Path(self.tmp.name) / "doctype.epub"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(
                "META-INF/container.xml",
                '<!DOCTYPE foo [<!ENTITY a "b">]><container><rootfiles/></container>',
            )
        with self.assertRaisesRegex(ExportError, "DOCTYPE"):
            extract_epub_structure(path)

    def test_encrypted_chapter_is_rejected(self):
        path = Path(self.tmp.name) / "drm.epub"
        make_epub(path, extra_files={
            "META-INF/encryption.xml":
                '<encryption xmlns="urn:test">'
                '<CipherReference URI="OEBPS/chapter0.xhtml"/></encryption>',
        })
        with self.assertRaises(ExportError):
            extract_epub_structure(path)

    def test_export_requires_structure_from_extract_epub_structure(self):
        path = Path(self.tmp.name) / "book.epub"
        make_epub(path)
        with self.assertRaises(ExportError):
            export_epub(path, {"nodes": [], "units": []}, {})

    def test_malformed_translations_mapping_is_rejected(self):
        path = Path(self.tmp.name) / "book.epub"
        make_epub(path)
        structure = extract_epub_structure(path)
        with self.assertRaises(ExportError):
            export_epub(path, structure, {"x": "not-a-dict"})


def _auto_accept_decisions(document):
    readings = build_readings(document)
    decisions = {}
    for page in document.pages:
        reading = next(r for r in readings if r["page_id"] == page.page_id)
        candidate = reading["alternatives"][0]
        if not candidate["usable"]:
            continue        # a blank chapter
        decisions[page.page_id] = {
            "origin": candidate["origin"], "candidate_hash": candidate["candidate_hash"],
            "actor": "test", "actor_kind": "human", "reason": "auto-accepted for test",
        }
    return decisions


def _canonical_epub_structure(path, **options):
    document = extract_epub(path, language="en", **options)
    return build_structure(document, decisions=_auto_accept_decisions(document))


class ExportFromCanonicalDocumentStructureTests(unittest.TestCase):
    """Session G: export_epub_from_document_structure bridges the
    canonical schema-2 document_structure (epub_extract.py's "digital-text"
    origin) onto this module's own epub-structure@1 export path -- the
    reconciliation flagged as still-open in audit/current_state.md."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "book.epub"
        make_epub(self.path)
        self.structure = _canonical_epub_structure(self.path)

    def _translations(self, prefix="טקסט מתורגם"):
        return {u["unit_id"]: {"text": f"{prefix} {i}", "approved": True}
                for i, u in enumerate(self.structure["units"])}

    def test_produces_a_valid_zip_epub_with_translated_text(self):
        translations = self._translations(prefix="TRANSLATED")
        result = export_epub_from_document_structure(self.path, self.structure, translations)
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            self.assertIn("mimetype", archive.namelist())
            chapter0 = archive.read("OEBPS/chapter0.xhtml").decode("utf-8")
        self.assertIn("TRANSLATED", chapter0)
        self.assertNotIn("A plain paragraph with no inline markup.", chapter0)

    def test_consecutive_paragraphs_merged_into_one_unit_record_a_limitation(self):
        # segmentation.py only ever merges consecutive plain "paragraph"
        # nodes (STRUCTURE_SCHEMA.md); chapter0's several short paragraphs
        # are exactly that case under the default word-count target.
        merged_units = [
            u for u in self.structure["units"]
            if len([l for l in self.structure["unit_node_links"] if l["unit_id"] == u["unit_id"]][0]["node_ids"]) > 1
        ]
        self.assertTrue(merged_units, "fixture no longer exercises the multi-node-unit merge path")
        result = export_epub_from_document_structure(self.path, self.structure, self._translations())
        self.assertTrue(any(l["kind"] == "units_merged_multiple_blocks" for l in result.limitations))

    def test_headings_list_and_quotation_are_never_merged_and_translate_1to1(self):
        translations = self._translations(prefix="HE")
        result = export_epub_from_document_structure(self.path, self.structure, translations)
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            chapter1 = archive.read("OEBPS/chapter1.xhtml").decode("utf-8")
        self.assertIn("HE", chapter1)
        self.assertNotIn("First item", chapter1)
        self.assertNotIn("A quoted passage.", chapter1)

    def test_mismatched_epub_raises_export_error_rather_than_mis_mapping(self):
        other_path = Path(self.tmp.name) / "other.epub"
        make_epub(other_path, extra_files={"OEBPS/extra.txt": "irrelevant"})
        # Structure was built from self.path; exporting against a
        # differently-shaped archive must fail closed, never silently
        # substitute text into the wrong element.
        mismatched = dict(self.structure)
        mismatched_readings = [dict(r) for r in self.structure["readings"]]
        for r in mismatched_readings:
            if r.get("selected"):
                r["page_number"] = r["page_number"] + 10
        mismatched["readings"] = mismatched_readings
        with self.assertRaises(ExportError):
            export_epub_from_document_structure(self.path, mismatched, self._translations())

    def test_requires_schema_2_structure(self):
        with self.assertRaises(ExportError):
            export_epub_from_document_structure(self.path, {"schema_version": 1}, {})


class MergedUnitSpreadTests(unittest.TestCase):
    """EXPORT-NIQQUD: a unit covering several EPUB blocks never leaves original text behind."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "book.epub"
        make_epub(self.path)
        self.structure = _canonical_epub_structure(self.path)
        links = {l["unit_id"]: l["node_ids"] for l in self.structure["unit_node_links"]}
        self.merged = next(u for u in self.structure["units"] if len(links[u["unit_id"]]) > 1)
        self.blocks = len(links[self.merged["unit_id"]])

    def _export(self, merged_text):
        translations = {u["unit_id"]: {"text": f"מתורגם {i}", "approved": True}
                        for i, u in enumerate(self.structure["units"])}
        translations[self.merged["unit_id"]] = {"text": merged_text, "approved": True}
        result = export_epub_from_document_structure(self.path, self.structure, translations)
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            return result, archive.read("OEBPS/chapter0.xhtml").decode("utf-8")

    def test_line_per_block_when_counts_match(self):
        lines = [f"שורה {i}" for i in range(self.blocks)]
        result, chapter0 = self._export("\n".join(lines))
        for line in lines:
            self.assertIn(f"<p>{line}", chapter0)
        for original in ("A plain paragraph with no inline markup.", "inside it.", "for more."):
            self.assertNotIn(original, chapter0)
        kinds = {l["kind"] for l in result.limitations}
        self.assertNotIn("missing_translation", kinds)
        self.assertNotIn("units_merged_multiple_blocks", kinds)

    def test_fewer_lines_empties_blocks_and_records_limitation(self):
        result, chapter0 = self._export("שורה אחת בלבד")
        self.assertEqual(chapter0.count("שורה אחת בלבד"), 1)
        self.assertNotIn("A plain paragraph with no inline markup.", chapter0)
        self.assertNotIn("for more.", chapter0)
        kinds = [l["kind"] for l in result.limitations]
        self.assertIn("units_merged_multiple_blocks", kinds)
        self.assertNotIn("missing_translation", kinds)

    def test_more_lines_are_all_kept_in_order(self):
        lines = [f"שורה {i}" for i in range(self.blocks + 2)]
        _, chapter0 = self._export("\n".join(lines))
        positions = [chapter0.index(line) for line in lines]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn("A plain paragraph with no inline markup.", chapter0)


class BlockWalkTests(unittest.TestCase):
    """Export finds the blocks extraction found, for new jobs and for jobs saved before walk 2."""

    BODY = ("<h1>Title<br/>Second</h1><blockquote><p>Quote one.</p><p>Quote two.</p></blockquote>"
            "<div>A div paragraph.</div><ul><li>Item <ul><li>Inner</li></ul></li></ul><p>Last.</p>")

    def _export(self, epub, structure=None, text=None):
        structure = structure or _canonical_epub_structure(epub)
        translations = {u["unit_id"]: {"text": text(u) if text else u["text"].upper()} for u in structure["units"]}
        result = export_epub_from_document_structure(io.BytesIO(epub), structure, translations)
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            chapters = [archive.read(n).decode("utf-8") for n in archive.namelist() if n.endswith("html")]
        return result, [re.sub(r">\s+<", "><", c.split("<body", 1)[-1].split(">", 1)[-1]) for c in chapters]

    def _epub(self, *bodies, **options):
        from tests.sources.test_long_docs_input import XHTML, build_epub
        return build_epub([(f"c{i}.xhtml", XHTML % b if b else "") for i, b in enumerate(bodies)], **options)

    def test_every_block_is_translated_once_in_place(self):
        _, (chapter,) = self._export(self._epub(self.BODY))
        self.assertEqual(chapter.replace("<span>ITEM</span>", "ITEM"),
                         "<h1>TITLE<br />SECOND</h1><blockquote><p>QUOTE ONE.</p><p>QUOTE TWO.</p></blockquote>"
                         "<div>A DIV PARAGRAPH.</div><ul><li>ITEM<ul><li>INNER</li></ul></li></ul><p>LAST.</p>"
                         "</body></html>")

    def test_a_job_saved_with_the_old_walk_still_exports(self):
        epub = self._epub(self.BODY)
        saved = json.loads(json.dumps(_canonical_epub_structure(epub, walk=1)))
        stages = {c["provenance"]["stage"] for r in saved["readings"] for c in r["alternatives"]}
        self.assertEqual(stages, {"digital-text-epub@1"})
        self.assertNotEqual([n["text"] for n in saved["nodes"]],
                            [n["text"] for n in _canonical_epub_structure(epub)["nodes"]])
        _, (chapter,) = self._export(epub, saved)
        self.assertIn("<h1>TITLESECOND</h1>", chapter)
        self.assertIn("QUOTE ONE.QUOTE TWO.", chapter)
        self.assertIn("<div>A div paragraph.</div>", chapter)       # the old walk never saw it
        self.assertIn("<p>LAST.</p>", chapter)

    def test_whatever_extraction_accepts_can_be_exported(self):
        cases = {"blank chapter": self._epub("<p>one</p>", "", "<p>two</p>"),
                 "empty spine": self._epub("<p>one</p>", "<p>two</p>", spine=False)}
        for name, epub in cases.items():
            with self.subTest(name):
                _, chapters = self._export(epub)
                self.assertEqual([c for c in chapters if c],
                                 ["<p>ONE</p></body></html>", "<p>TWO</p></body></html>"])

    def test_blocks_with_line_breaks_keep_their_own_lines(self):
        result, (chapter,) = self._export(self._epub("<p>a<br/>b</p><p>c</p>"))
        self.assertIn("<p>A<br />B</p><p>C</p>", chapter)
        self.assertEqual({lim["kind"] for lim in result.limitations}, set())

    def test_line_breaks_of_a_verse_and_line_ends_of_the_file(self):
        for source, translation, expected in (
                ("one<br/>two<br/><br/>three", "אחת\nשתיים\n\nשלוש", "אחת<br />שתיים<br /><br />שלוש"),
                ("<i>one</i>\ntwo<br/>three", "אחת\nשתיים\nשלוש", "אחת שתיים<br />שלוש"),
                # line ends of the file, one of them gone in the translation: none in the middle of a sentence
                ("<i>one</i>\ntwo\nthree\nfour", "אחת שתיים\nשלוש.\nארבע", "אחת שתיים שלוש.<br />ארבע"),
                ("a<br/>b<br/>c", "אחת\nשתיים", "אחת<br />שתיים"), ("one", "אחת\nπ שתיים", "אחת<br />π שתיים"),
                ("one", "אחת\n) שתיים", "אחת<br />\u200e)\u200e שתיים"),
                ('a<br/>note<a href="n">1</a>', "א\nהערה1", 'א<br />הערה<a href="n">1</a>')):
            with self.subTest(source):
                _, (chapter,) = self._export(self._epub(f"<p>{source}</p>"), text=lambda _: translation)
                self.assertEqual(chapter, f"<p>{expected}</p></body></html>")

    def test_the_table_of_contents_takes_the_translated_headings(self):
        lines = {"src/a.xhtml": [("i", "ראשון"), ("theherosreturn", "שיבת הגיבור"), ("some text", "טקסט")]}
        ncx = ('<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" xml:lang="fr"><docTitle><text>Titre</text></docTitle><navMap>'
               '<navPoint id="n1"><navLabel><text>I: The Hero’s Return</text></navLabel><content src="src/a.xhtml#x"/>'
               '<navPoint id="n2"><navLabel><text>Cover</text></navLabel><content src="cover.xhtml"/></navPoint>'
               '<navPoint id="n3"><navLabel><text>Out</text></navLabel><content src="../../a"/></navPoint></navPoint></navMap></ncx>').encode()
        out = epub._rewrite_contents(ncx, "toc.ncx", lines).decode()
        self.assertEqual(re.findall("<text>(.*?)</text>", out), ["Titre", "ראשון: שיבת הגיבור", "Cover", "Out"])
        self.assertEqual(re.findall('src="(.*?)"', out), ["src/a.xhtml#x", "cover.xhtml", "../../a"])
        self.assertIn('xml:lang="he"', out)
        nav = ('<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops"><body><nav epub:type="toc">'
               '<a href="a.xhtml"><b>The</b> Hero’s Return</a></nav></body></html>').encode()
        out = epub._rewrite_contents(nav, "src/nav.xhtml", lines).decode()
        self.assertIn('<nav epub:type="toc"><a href="a.xhtml">שיבת הגיבור</a></nav>', out)
        self.assertIn('dir="rtl"', out)
        self.assertIs(epub._rewrite_contents(ncx, "toc.ncx", {}), ncx)

    def test_signs_of_the_speakers_are_not_turned_round(self):
        for text, expected in ((") שלום", "<>)<> שלום"), ("¿’ שלום", "<>¿’<> שלום"), ("‘, שלום", "<>‘,<> שלום"),
                               ("π שלום", "π שלום"), ("— שלום", "— שלום"), ("?! שלום", "?! שלום"), ("(כך) שלום", "(כך) שלום"),
                               (") ¬ π", "<>) ¬ π<>"), ("∂ ~ ◊", "<>∂ ~ ◊<>"), ("— ?!", "— ?!"), ("Old Town 5", "Old Town 5")):
            self.assertEqual(epub._hold_signs(text), expected.replace("<>", "\u200e"), text)

    def test_links_never_repeat_their_source_words(self):
        cases = (
            # the whole block is a link: the translation goes inside it
            ('<a id="t"/><a href="x"><b id="n"/>Chapter One</a>', "פרק אחד",
             '<a id="t" /><a href="x"><b id="n" />פרק אחד</a>', {"inline_markup_flattened"}),
            ('<a href="x">Chapter One</a>', "פרק אחד", '<a href="x">פרק אחד</a>', set()),
            # a note number, also after an equal number that is no link
            ('In part 1 a note<a href="n"><sup>1</sup></a>.', "בחלק 1 הערה1.",
             'בחלק 1 הערה<a href="n"><sup>1</sup></a>.', set()),
            ('Section 1.1 ends.<a href="n">1</a>', "סעיף 1.1 נגמר.1",
             'סעיף 1.1 נגמר.<a href="n">1</a>', set()),
            # translated words: only an arrow is left of the link
            ('See <a href="x">this site</a> now', "ראו אתר זה כעת",
             'ראו אתר זה כעת <a href="x">\u2197</a>', {"inline_markup_flattened"}),
            # links and formulas in one block
            ('<math><mi>x</mi></math> and <a href="n">2</a>', "⟦x⟧ וגם 2",
             '<math><mi>x</mi></math> וגם <a href="n">2</a>', set()),
        )
        for source, translation, expected, limitations in cases:
            with self.subTest(source):
                result, (chapter,) = self._export(self._epub(f"<p>{source}</p>"), text=lambda _: translation)
                self.assertEqual(chapter, f"<p>{expected}</p></body></html>")
                self.assertEqual({lim["kind"] for lim in result.limitations}, limitations)


class SplitBlockTests(unittest.TestCase):
    """One long EPUB block cut into several units keeps the translation of all of them."""

    def setUp(self):
        from tests.sources.test_long_docs_input import XHTML, build_epub
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "long.epub"
        words = " ".join(["word"] * 19)
        body = " ".join(f"Sentence{i} {words}." for i in range(300))
        self.path.write_bytes(build_epub([("c.xhtml", XHTML % f"<h1>Title</h1><p>{body}</p><p>Last one.</p>")]))
        self.structure = _canonical_epub_structure(self.path)
        nodes = [l["node_ids"] for l in self.structure["unit_node_links"]]
        self.split = [l["unit_id"] for l in self.structure["unit_node_links"] if nodes.count(l["node_ids"]) > 1]
        self.assertGreater(len(self.split), 2, "fixture no longer splits the long block")

    def _export(self, translations):
        result = export_epub_from_document_structure(self.path, self.structure, translations)
        with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
            return result, archive.read("OEBPS/c.xhtml").decode("utf-8")

    def test_every_part_is_exported_in_source_order(self):
        translations = {u["unit_id"]: {"text": f"חלק{i}.", "approved": True}
                        for i, u in enumerate(self.structure["units"])}
        expected = " ".join(translations[uid]["text"] for uid in self.split)
        result, chapter = self._export(dict(reversed(list(translations.items()))))
        self.assertIn(expected, chapter)
        self.assertNotIn("Sentence", chapter)
        self.assertEqual(result.limitations, [])

    def test_missing_part_keeps_its_source_text_and_is_reported(self):
        translations = {u["unit_id"]: {"text": "תורגם.", "approved": True} for u in self.structure["units"]}
        missing = self.split[1]
        del translations[missing]
        source = next(u["text"] for u in self.structure["units"] if u["unit_id"] == missing)
        result, chapter = self._export(translations)
        self.assertIn("תורגם. " + source.strip() + " תורגם.", chapter)
        self.assertEqual([(l["kind"], l["unit_id"]) for l in result.limitations], [("missing_translation", missing)])


class SplitAcrossBlocksTests(unittest.TestCase):
    def test_exact_and_proportional(self):
        from scholarly_translation.export.epub import _split_across_blocks
        self.assertEqual(_split_across_blocks("א\n\nב", ["x", "y"]), (["א", "ב"], True))
        parts, exact = _split_across_blocks("א\nב\nג", ["x" * 10, "y" * 10])
        self.assertFalse(exact)
        self.assertEqual(" ".join(parts).split(), ["א", "ב", "ג"])
        self.assertEqual(_split_across_blocks("א", ["x", "y", "z"])[0].count(""), 2)


class InputFormatDeterminesEpubOutputFormatTests(unittest.TestCase):
    def test_epub_input_produces_a_valid_zip_epub_by_default(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            path = Path(tmp.name) / "book.epub"
            make_epub(path)
            structure = extract_epub_structure(path)
            translations = _translations_for(structure)
            result = export_epub(path, structure, translations)
            with zipfile.ZipFile(io.BytesIO(result.content)) as archive:
                self.assertIn("mimetype", archive.namelist())
                self.assertIn("META-INF/container.xml", archive.namelist())
        finally:
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
