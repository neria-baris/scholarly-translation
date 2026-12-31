import unittest

from scholarly_translation.review.semantic_review import detect_risk_triggers


class TriggerTests(unittest.TestCase):
    def tokens(self, text, language, kind, **kw):
        found = detect_risk_triggers({"text": text, "warnings": []}, language, [], **kw)
        return [t["source_token"] for t in found if t["type"] == kind]

    def test_contracted_and_other_negations(self):
        self.assertEqual(self.tokens("He didn't agree, and it isn’t true. Nothing changed.", "en", "negation"),
                         ["Nothing", "didn't", "isn’t"])
        self.assertEqual(self.tokens("Il n'est guère venu, ni lui.", "fr", "negation"), ["guère", "ni", "n'"])
        self.assertEqual(self.tokens("The student went.", "en", "negation"), [])

    def test_the_end_of_a_number_is_no_footnote_mark(self):
        self.assertEqual(self.tokens("About 3.14 of 1,000 cases.12 End", "en", "footnote_marker", academic=True), ["12"])

    def test_plain_sentence_has_no_flag(self):
        self.assertEqual(detect_risk_triggers(
            {"text": "A calm and ordinary sentence here.", "warnings": []}, "en", []), [])

    def test_negation_and_quantifier_in_one_unit(self):
        text = "The argument is not valid in all cases."
        self.assertEqual(self.tokens(text, "en", "negation"), ["not"])
        self.assertEqual(self.tokens(text, "en", "quantifier"), ["all"])

    def test_japanese_unit_is_flagged_as_context_dependent(self):
        self.assertEqual(self.tokens("定理3は成り立つ。", "ja", "japanese_context_dependence"), ["定理3は成り立つ。"])

    def test_a_finding_without_a_place_in_the_source_is_a_flag_too(self):
        # A footnote mark the model dropped, put back at the end of its unit: stopped the whole job.
        found = detect_risk_triggers({"text": "Plain words.[^1]", "warnings": []}, "en",
                                     [{"type": "note_mark_relocated", "unit_id": "u1"}])
        self.assertEqual([t["type"] for t in found], ["formal_finding"])

    def test_ocr_warning_and_draft_findings_become_flags(self):
        unit = {"text": "Theorem 3 holds here.", "warnings": ["low_confidence"]}
        findings = [{"type": kind, "source_char_start": 0, "source_char_end": 7, "source_token": "Theorem"}
                    for kind in ("missing_number", "unapproved_loaded_term")]
        found = detect_risk_triggers(unit, "en", findings)
        self.assertEqual([(t["type"], t["source_token"]) for t in found],
                         [("ocr_source_uncertainty", "low_confidence"), ("formal_finding", "Theorem"),
                          ("unapproved_loaded_term", "Theorem")])


if __name__ == "__main__":
    unittest.main()
