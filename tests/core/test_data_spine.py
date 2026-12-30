import copy
import hashlib
import json
import unittest

from scholarly_translation.core.records import Document, Page, RecordValidationError, Segment


def _document():
    text = "これは合成のオフラインテスト文です。"
    return Document(
        schema_version=3, document_id="d1", document_version=1, language="ja",
        source_kind="synthetic", source_uri="file:///source.txt",
        pages=[Page(page_id="p1", document_id="d1", page_number=1, source_text=text, segments=[
            Segment(segment_id="s1", page_id="p1", order=1, text=text, source_char_start=0,
                    source_char_end=len(text), region_id="r1")])],
        stage_id="synthetic", stage_version=1, input_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        status="synthetic",
    )


class DataSpineTests(unittest.TestCase):
    def test_json_round_trip_keeps_source_and_metadata(self):
        doc = _document()
        self.assertEqual(Document.from_dict(json.loads(json.dumps(doc.to_dict()))).to_dict(), doc.to_dict())

    def test_legacy_reading_never_invents_input_hash(self):
        data = _document().to_dict()
        data["schema_version"] = 1
        for field in ("stage_id", "stage_version", "input_hash", "status", "warnings"):
            data.pop(field)
        old_id = data["document_id"]
        doc = Document.from_dict(data)
        self.assertEqual(doc.document_id, old_id)
        self.assertEqual(doc.input_hash, "unknown")
        self.assertIn("legacy_input_hash_unavailable", doc.warnings)
        current = copy.deepcopy(data)
        current["schema_version"] = 2
        with self.assertRaises(RecordValidationError):
            Document.from_dict(current)
