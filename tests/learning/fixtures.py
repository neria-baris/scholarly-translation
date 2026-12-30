"""Shared synthetic records for the learning tests."""
from scholarly_translation.learning.contracts import source_hash, text_hash, validate_source


def fixture_source(book_id="book-one"):
    result = {"schema_version": 1, "book_id": book_id, "revision": 1, "title": "ספר לדוגמה",
              "origin": {"kind": "hebrew_epub", "original_hash": text_hash("synthetic"),
                         "source_job_id": None, "source_revision": None},
              "chapters": [{"chapter_id": "chapter-one", "title": "פרק ראשון", "units": [
                  {"unit_id": "unit-one", "kind": "paragraph", "text": "הילד הביט בבית ואז הלך בדרך הארוכה אל העיר. היום היה יפה והספר נשאר על השולחן."}]}]}
    result["source_hash"] = source_hash(result)
    return validate_source(result)
