import unittest

from scholarly_translation.core.records import (
    Document,
    Page,
    RecordValidationError,
    Segment,
)
from scholarly_translation.core.store import deterministic_id


class RecordValidationTests(unittest.TestCase):
    def test_segment_rejects_empty_id(self):
        with self.assertRaises(RecordValidationError):
            Segment(
                segment_id="",
                page_id="p1",
                order=1,
                text="x",
                source_char_start=0,
                source_char_end=1,
            )

    def test_segment_rejects_negative_span(self):
        with self.assertRaises(RecordValidationError):
            Segment(
                segment_id="s1",
                page_id="p1",
                order=1,
                text="x",
                source_char_start=5,
                source_char_end=2,
            )

    def test_page_rejects_mismatched_parent(self):
        segment = Segment(
            segment_id="s1",
            page_id="other-page",
            order=1,
            text="x",
            source_char_start=0,
            source_char_end=1,
        )
        with self.assertRaises(RecordValidationError):
            Page(page_id="p1", document_id="d1", page_number=1, segments=[segment])

    def test_document_rejects_nonpositive_version(self):
        with self.assertRaises(RecordValidationError):
            Document(
                schema_version=1,
                document_id="d1",
                document_version=0,
                language="he",
                source_kind="synthetic",
                source_uri="x",
                pages=[],
            )

    def test_document_rejects_unsupported_schema_version(self):
        with self.assertRaises(RecordValidationError):
            Document(
                schema_version=99,
                document_id="d1",
                document_version=1,
                language="he",
                source_kind="synthetic",
                source_uri="x",
                pages=[],
            )

    def test_document_rejects_bool_schema_version(self):
        with self.assertRaises(RecordValidationError):
            Document.from_dict(
                {
                    "schema_version": True,
                    "document_id": "d1",
                    "document_version": 1,
                    "language": "he",
                    "source_kind": "synthetic",
                    "source_uri": "x",
                    "pages": [],
                }
            )

    def test_segment_rejects_span_length_mismatch(self):
        with self.assertRaises(RecordValidationError):
            Segment(
                segment_id="s1",
                page_id="p1",
                order=1,
                text="hello",
                source_char_start=0,
                source_char_end=999999,
            )

    def test_document_from_dict_rejects_none_page(self):
        with self.assertRaises(RecordValidationError):
            Document.from_dict(
                {
                    "schema_version": 1,
                    "document_id": "d1",
                    "document_version": 1,
                    "language": "he",
                    "source_kind": "synthetic",
                    "source_uri": "x",
                    "pages": [None],
                }
            )

    def test_page_rejects_duplicate_segment_ids(self):
        segment_a = Segment(
            segment_id="s1", page_id="p1", order=1, text="a",
            source_char_start=0, source_char_end=1,
        )
        segment_b = Segment(
            segment_id="s1", page_id="p1", order=2, text="b",
            source_char_start=1, source_char_end=2,
        )
        with self.assertRaises(RecordValidationError):
            Page(page_id="p1", document_id="d1", page_number=1, segments=[segment_a, segment_b])

    def test_document_rejects_duplicate_page_numbers(self):
        page_a = Page(page_id="p1", document_id="d1", page_number=1, segments=[])
        page_b = Page(page_id="p2", document_id="d1", page_number=1, segments=[])
        with self.assertRaises(RecordValidationError):
            Document(
                schema_version=1,
                document_id="d1",
                document_version=1,
                language="he",
                source_kind="synthetic",
                source_uri="x",
                pages=[page_a, page_b],
            )


class DeterministicIdTests(unittest.TestCase):
    def test_same_inputs_same_id(self):
        self.assertEqual(deterministic_id("a", "1", "2"), deterministic_id("a", "1", "2"))

    def test_different_inputs_different_id(self):
        self.assertNotEqual(deterministic_id("a", "1"), deterministic_id("a", "2"))

    def test_no_boundary_ambiguity_across_parts(self):
        self.assertNotEqual(
            deterministic_id("a|b", "c"), deterministic_id("a", "b|c")
        )


if __name__ == "__main__":
    unittest.main()
