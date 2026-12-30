"""False and missed findings of the deterministic output checks."""
import unittest

from scholarly_translation.core import target_languages as tl
from scholarly_translation.review import output_checks as oc


class OutputCheckTests(unittest.TestCase):
    HE = tl.load("he")

    def kinds(self, source, target, language="en", **kw):
        return [f["type"] for f in oc.run_output_checks(source, target, language, pack=self.HE, **kw)]

    def name(self, source, hebrew, target):
        names = [{"source": source, "hebrew": hebrew, "kind": "place"}]
        return oc._names(f"He went to {source}.", target, names, self.HE)

    def test_a_name_is_found_in_its_other_correct_spellings(self):
        self.assertEqual(self.name("the Cellar", "המרתף", "הוא ירד למרתף."), [])
        self.assertEqual(self.name("the Cellar", "הַמַּרְתֵּף", "ושבמרתף היה חשוך."), [])
        self.assertEqual(self.name("John", "ג'ון", "הוא הלך אל ג׳ון."), [])
        self.assertEqual(self.name("USA", "ארה\"ב", "הוא הלך לארה״ב."), [])
        self.assertEqual(self.name("Ben-Gurion", "בן-גוריון", "הוא הלך לבן־גוריון."), [])
        self.assertEqual(self.name("the Cellar", "המרתף", "הוא ירד אל המטבח.")[0]["target_evidence"], "המרתף")
        self.assertEqual(self.name("Ben-Gurion", "בן־גוריון", "הוא הלך.")[0]["target_evidence"], "בן־גוריון")
        self.assertTrue(self.name("the Mountain", "ההר", "דבהר אחר."))       # not after a prefix

    def test_japanese_sentences_are_counted_without_spaces(self):
        self.assertIn("sentence_count", self.kinds("彼は歩いた。海は静かだった。空は青い。鳥が鳴く。夜になった。彼は寝た。",
                                                   "הוא הלך לישון.", "ja"))

    def test_copied_text_is_found_beside_one_cjk_character(self):
        source = "The word 道 means the way that can be told to every other person here."
        found = oc._copied_run(source, "המילה means the way that can be told to every other person here.")
        self.assertEqual([f["type"] for f in found], ["copied_source_run"])

    def test_copied_span_is_not_shifted_by_a_formula(self):
        source = "Let ⟦formula=1234567⟧ be given. The quick brown fox jumps over the lazy dog."
        found = oc._copied_run(source, "יהי נתון. The quick brown fox jumps over the lazy dog.")[0]
        self.assertEqual(found["source_token"], "The quick brown fox jumps over the lazy")
        self.assertEqual(source[found["source_char_start"]:found["source_char_end"]], found["source_token"])

    def test_term_is_looked_up_as_a_word_in_any_case(self):
        term = [{"source_term": "art", "target_term": "אמנות"}]
        self.assertIn("term_missing", self.kinds("Art is long.", "הציור ארוך.", terms=term))
        self.assertNotIn("term_missing", self.kinds("A particular case.", "מקרה מסוים.", terms=term))
        pair = [{"source_term": "Will", "target_term": "ויל"}, {"source_term": "will", "target_term": "רצון"}]
        self.assertEqual(self.kinds("Will came.", "ויל הגיע.", terms=pair), [])


if __name__ == "__main__":
    unittest.main()
