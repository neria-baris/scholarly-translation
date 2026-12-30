import copy
import tempfile
import unittest
from pathlib import Path

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

from scholarly_translation.translate.glossary import (
    GlossaryError, new_store as new_glossary_store, propose_rule, resolve_applicable,
    review_rule, validate_glossary,
)
from scholarly_translation.sources.pdf_extract import extract_pdf
from scholarly_translation.core.segmentation import build_structure
from scholarly_translation.core.source_reading import build_readings
from scholarly_translation.core.source_reading import fingerprint


def _build_fixture_pdf(path) -> None:
    c = canvas.Canvas(str(path), pagesize=LETTER)
    width, height = LETTER
    c.setFont("Helvetica", 14)
    c.drawString(72, height - 100, "The logos is central to the argument.")
    c.drawString(72, height - 130, "Later the logos returns once more.")
    c.showPage()
    c.save()


def _human_decision(candidate, reason="verified against page image") -> dict:
    return {
        "origin": candidate["origin"], "candidate_hash": candidate["candidate_hash"],
        "actor": "reviewer@example.org", "actor_kind": "human", "reason": reason,
    }


def _build_structure(tmp_path):
    pdf_path = tmp_path / "fixture.pdf"
    _build_fixture_pdf(pdf_path)
    document = extract_pdf(pdf_path, language="en")
    page = document.pages[0]
    from scholarly_translation.core.source_reading import build_readings
    reading = build_readings(document)[0]
    candidate = next(c for c in reading["alternatives"] if c["origin"] == "digital")
    decisions = {page.page_id: _human_decision(candidate)}
    # Pin a small word-count ceiling so the two short fixture sentences stay
    # separate units under the default logical-structure grouping policy
    # (the policy's merge-toward-target behavior is covered separately in
    # tests/test_structure_v2.py).
    return build_structure(document, decisions=decisions, unit_policy={"max_unit_words": 1})


class GlossaryProposalAndReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.structure = _build_structure(Path(self.tmp.name))
        self.unit = self.structure["units"][0]
        self.term_start = self.unit["text"].index("logos") + self.unit["source_char_start"]
        self.term_end = self.term_start + len("logos")

    def tearDown(self):
        self.tmp.cleanup()

    def test_propose_is_not_effective_until_approved(self):
        store = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס", loaded=True,
        )
        rule = store["rules"][0]
        self.assertEqual(rule["status"], "proposed")
        self.assertEqual(rule["source_term"], "logos")
        self.assertTrue(rule["loaded"])
        validate_glossary(store)

        resolution = resolve_applicable(store, self.structure, self.unit["unit_id"])
        self.assertEqual(resolution["approved_rules"], [])
        self.assertEqual(len(resolution["proposed_rules"]), 1)
        self.assertEqual(resolution["status"], "ready")

    def test_human_approval_makes_rule_applicable_and_effective(self):
        store = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס", loaded=True,
        )
        rule = store["rules"][0]
        store = review_rule(
            store, rule["rule_id"], rule["version"], fingerprint(rule),
            "editor@example.org", "human", "approved after cross-check", "approved",
        )
        approved = store["rules"][-1]
        self.assertEqual(approved["status"], "approved")
        self.assertEqual(approved["version"], 2)

        resolution = resolve_applicable(store, self.structure, self.unit["unit_id"])
        self.assertEqual(resolution["status"], "ready")
        self.assertEqual(len(resolution["approved_rules"]), 1)
        self.assertEqual(resolution["approved_rules"][0]["target_term"], "לוגוס")
        return store, resolution

    def test_model_actor_cannot_approve(self):
        store = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס",
        )
        rule = store["rules"][0]
        with self.assertRaises(GlossaryError):
            review_rule(
                store, rule["rule_id"], rule["version"], fingerprint(rule),
                "model-agent", "model", "auto-approved", "approved",
            )

    def test_stale_expected_fingerprint_rejected(self):
        store = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס",
        )
        rule = store["rules"][0]
        store = review_rule(
            store, rule["rule_id"], rule["version"], fingerprint(rule),
            "editor@example.org", "human", "approved", "approved",
        )
        with self.assertRaises(GlossaryError):
            review_rule(
                store, rule["rule_id"], rule["version"], fingerprint(rule),
                "editor@example.org", "human", "revise again", "approved", target_term="other",
            )

    def test_persisted_review_history_rejects_reordering_and_tampering(self):
        store = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס",
        )
        proposal = store["rules"][0]
        store = review_rule(
            store, proposal["rule_id"], proposal["version"], fingerprint(proposal),
            "editor@example.org", "human", "approved", "approved",
        )

        reordered = copy.deepcopy(store)
        reordered["rules"].reverse()
        with self.assertRaises(GlossaryError):
            validate_glossary(reordered)

        tampered = copy.deepcopy(store)
        tampered["rules"][0]["target_term"] = "שונה"
        with self.assertRaises(GlossaryError):
            validate_glossary(tampered)

    def test_conflicting_approved_targets_need_human(self):
        second_unit = self.structure["units"][1]
        second_start = second_unit["text"].index("logos") + second_unit["source_char_start"]
        second_end = second_start + len("logos")

        store = new_glossary_store()
        store = propose_rule(store, self.structure, self.unit["unit_id"], "en",
                              self.term_start, self.term_end, "לוגוס")
        rule_a = store["rules"][0]
        store = review_rule(store, rule_a["rule_id"], rule_a["version"], fingerprint(rule_a),
                             "editor@example.org", "human", "approve a", "approved")

        store = propose_rule(store, self.structure, second_unit["unit_id"], "en",
                              second_start, second_end, "מילה")
        rule_b = store["rules"][-1]
        store = review_rule(store, rule_b["rule_id"], rule_b["version"], fingerprint(rule_b),
                             "editor@example.org", "human", "approve b", "approved")

        resolution = resolve_applicable(store, self.structure, self.unit["unit_id"])
        self.assertEqual(resolution["status"], "needs_human")
        self.assertEqual(resolution["approved_rules"], [])
        self.assertIn("conflicting_approved_target:logos", resolution["warnings"])

    def test_invalid_span_rejected(self):
        with self.assertRaises(GlossaryError):
            propose_rule(new_glossary_store(), self.structure, self.unit["unit_id"], "en",
                         self.unit["source_char_start"] - 1, self.term_end, "x")

    def test_unresolved_unit_rejected(self):
        with self.assertRaises(GlossaryError):
            propose_rule(new_glossary_store(), self.structure, "unknown-unit", "en", 0, 1, "x")

    def test_unrelated_proposal_and_scoped_rule_revision_preserve_other_unit(self):
        other = self.structure["units"][1]
        other_resolution = resolve_applicable(new_glossary_store(), self.structure, other["unit_id"])

        proposed = propose_rule(
            new_glossary_store(), self.structure, self.unit["unit_id"], "en",
            self.term_start, self.term_end, "לוגוס",
            scope={"document_ids": [], "unit_ids": [self.unit["unit_id"]]},
        )
        proposal = proposed["rules"][0]
        approved = review_rule(
            proposed, proposal["rule_id"], proposal["version"], fingerprint(proposal),
            "editor@example.org", "human", "approved", "approved",
        )
        rule = approved["rules"][-1]
        revised = review_rule(
            approved, rule["rule_id"], rule["version"], fingerprint(rule),
            "editor@example.org", "human", "revised terminology", "approved",
            target_term="מונח מתוקן",
        )
        for glossary in (proposed, approved, revised):
            resolution = resolve_applicable(glossary, self.structure, other["unit_id"])
            self.assertEqual(resolution["policy_fingerprint"], other_resolution["policy_fingerprint"])


class TerminologyContractRegressionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.structure = _build_structure(self.folder)
        self.unit = self.structure["units"][0]
        self.uid = self.unit["unit_id"]
        start = self.unit["text"].index("logos") + self.unit["source_char_start"]
        self.proposal = propose_rule(new_glossary_store(),self.structure,self.uid,"en",start,start+5,
                                     "fixture target",loaded=True,
                                     scope={"document_ids":[],"unit_ids":[self.uid]})
        rule = self.proposal["rules"][0]
        self.glossary = review_rule(self.proposal,rule["rule_id"],1,fingerprint(rule),
                                    "fixture-human","human","construction simulation","approved")

    def _policy(self, glossary, structure, uid):
        return resolve_applicable(glossary,structure,uid)["policy_fingerprint"]

    def test_source_context_history_and_aliasing(self):
        old = copy.deepcopy(self.proposal)
        context = self.proposal["rules"][0]["source_context"]
        self.assertEqual(context["text"],self.unit["text"])
        self.assertEqual(context["source_uri"],self.structure["source_uri"])
        reviewed = copy.deepcopy(self.glossary)
        reviewed["rules"][0]["source_context"]["text"] = "wrong"
        self.assertEqual(self.proposal,old)
        with self.assertRaises(GlossaryError):
            validate_glossary(reviewed)
        bad = copy.deepcopy(self.glossary)
        bad["rules"].reverse()
        with self.assertRaises(GlossaryError):
            validate_glossary(bad)
        bad = copy.deepcopy(self.glossary)
        bad["rules"][-1]["review"]["expected_rule_fingerprint"] = "0"*64
        with self.assertRaises(GlossaryError):
            validate_glossary(bad)
        resolution = resolve_applicable(self.glossary,self.structure,self.uid)
        resolution["approved_rules"][0]["target_term"] = "mutated copy"
        self.assertEqual(self.glossary["rules"][-1]["target_term"],"fixture target")

    def test_malformed_stores_and_invalid_proposal_rejected(self):
        for field,value in (("rules",None),("schema_version",True)):
            bad = copy.deepcopy(self.glossary);bad[field] = value
            with self.subTest(field=field),self.assertRaises(GlossaryError):
                validate_glossary(bad)
        start = self.unit["source_char_start"]
        for kw in ({"scope":{}},{"source_language":"fr"}):
            args = dict(store=new_glossary_store(),structure=self.structure,unit_id=self.uid,
                        source_language="en",source_char_start=start,source_char_end=start+3,target_term="fixture")
            args.update(kw)
            with self.assertRaises(GlossaryError):
                propose_rule(**args)

    def test_scope_change_changes_only_the_dependent_policy(self):
        other = self.structure["units"][1]["unit_id"]
        r = self.glossary["rules"][-1]
        updated = review_rule(self.glossary,r["rule_id"],r["version"],fingerprint(r),
                              "fixture-human","human","simulated revised terminology","approved",target_term="new fixture target")
        self.assertNotEqual(self._policy(updated,self.structure,self.uid),
                            self._policy(self.glossary,self.structure,self.uid))
        self.assertEqual(self._policy(updated,self.structure,other),self._policy(self.glossary,self.structure,other))
        self.assertEqual(self.glossary["rules"][-1]["target_term"],"fixture target")

    def test_review_metadata_change_keeps_the_policy(self):
        r = self.glossary["rules"][-1]
        updated = review_rule(self.glossary,r["rule_id"],r["version"],fingerprint(r),
                              "another-fixture-human","human","same policy checked again","approved")
        self.assertEqual(self._policy(self.glossary,self.structure,self.uid),
                         self._policy(updated,self.structure,self.uid))

    def test_boundary_round_trip_raises_the_unit_version(self):
        document = extract_pdf(self.folder/"fixture.pdf",language="en")
        decisions = {r["page_id"]:_human_decision(r["alternatives"][0]) for r in build_readings(document)}
        merged = build_structure(document,decisions=decisions,previous=self.structure,
                                 boundaries={document.pages[0].page_id:[[0,len(document.pages[0].source_text)]]})
        restored = build_structure(document,decisions=decisions,previous=merged,
                                   unit_policy={"max_unit_words": 1})
        self.assertEqual(restored["units"][0]["unit_id"],self.uid)
        self.assertEqual(restored["units"][0]["unit_version"],3)

    def test_other_language_and_document_policy_does_not_invalidate(self):
        pdf = self.folder/"fr.pdf"
        c = canvas.Canvas(str(pdf),pagesize=LETTER)
        c.drawString(72,700,"Le logos est un terme dans cette phrase.")
        c.save()
        doc = extract_pdf(pdf,language="fr")
        decisions = {r["page_id"]:_human_decision(r["alternatives"][0]) for r in build_readings(doc)}
        structure = build_structure(doc,decisions=decisions)
        unit = structure["units"][0]
        start = unit["source_char_start"] + unit["text"].index("logos")
        extra = propose_rule(self.glossary,structure,unit["unit_id"],"fr",start,start+5,"fixture fr")
        rule = extra["rules"][-1]
        extra = review_rule(extra,rule["rule_id"],1,fingerprint(rule),"fixture-human","human","simulation","approved")
        self.assertEqual(self._policy(extra,self.structure,self.uid),self._policy(self.glossary,self.structure,self.uid))


if __name__ == "__main__":
    unittest.main()
