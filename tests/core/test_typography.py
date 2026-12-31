"""CLEAN-TEXT-1: mechanical clean-up of a translated unit."""
import unittest

from scholarly_translation.core import target_languages, typography


class TypographyTests(unittest.TestCase):
    def test_one_form_for_each_mark(self):
        for text, expected in (
                ("ג'וזיה ואוז'יה", 'ג׳וזיה ואוז׳יה'), ("עמ' 343", 'עמ׳ 343'), ("אינץ',", 'אינץ׳,'),
                ('בע"מ וארה"ב', 'בע״מ וארה״ב'), ('„המעגל הגדול” שימש', '״המעגל הגדול״ שימש'),
                ('הן “אמיתיות”, כלומר', 'הן ״אמיתיות״, כלומר'), ('"בוא" "הנה"', '״בוא״ ״הנה״'),
                ('אבל...״', 'אבל…״'), ('לאחר מכן . . .', 'לאחר מכן…'), ('תודעה **של דבר מה**.', 'תודעה של דבר מה.'),
                ('שתי  מילים', 'שתי מילים'), ('אותם «עיונים» ו« ניגודים »', 'אותם ״עיונים״ ו״ניגודים״')):
            self.assertEqual(typography.clean('source', text), expected)
            self.assertEqual(typography.clean('source', expected), expected)

    def test_dialogue_of_a_french_novel(self):
        for text, expected in (
                ('« שלום », אמר.', '״שלום״, אמר.'), ('« אמר לי: « בוא ». ואז הלך. »', '״אמר לי: ״בוא״. ואז הלך.״'),
                ('« שלום, אמר. מה שלומך?\n» המשך.\nהוא הלך. »', '״שלום, אמר. מה שלומך?\n״המשך.\nהוא הלך.״'),
                ('סוף. » הוא קם. « ועכשיו? »', 'סוף.״ הוא קם. ״ועכשיו?״'), ('אמר »שלום« והלך.', 'אמר ״שלום״ והלך.'),
                ('« קראתי את «L’Étranger». »', '״קראתי את ״L’Étranger״.״'), ('הסדר a « b », כלומר', 'הסדר a « b », כלומר'),
                ('— בוא, אמר. — לא!', '— בוא, אמר. — לא!'), ('הסימן a « b קטן', 'הסימן a « b קטן')):
            self.assertEqual(typography.clean('source', text), expected)
            self.assertEqual(typography.clean('source', expected), expected)

    def test_guillemets_around_a_sign_or_one_word(self):
        for text, expected in (("המילה « eau », אמר", "המילה ״eau״, אמר"), ("ב«Pléiade»", "ב״Pléiade״"), ("הסימן «Ω6» כאן", "הסימן ״Ω6״ כאן"),
                               ("הגל: «! – !».", "הגל: ״! – !״."), ("ראו «Les mots et les choses»", "ראו «Les mots et les choses»"),
                               ("Voir « eau »", "Voir « eau »")):
            self.assertEqual(typography.clean("x", text), expected)

    def test_a_sign_that_opens_a_paragraph_is_not_lost(self):
        self.assertEqual(typography.clean(') Il vient.\n\n— Oui.\n¿’ Non.\n\nπ Bien. (a)', 'הוא בא.\n— כן.\n¿׳ לא.\nπ טוב. (א)'),
                         ') הוא בא.\n— כן.\n¿’ לא.\nπ טוב. (א)')
        for source, text in ((') Il vient.', 'הוא בא.\nכן.'), ('« Oui »', '״כן״'), ('* Note', 'הערה'), ('§ 12', 'סעיף 12'), ('?! Non', 'לא')):
            self.assertEqual(typography.clean(source, text), text)

    def test_leaves_what_is_not_a_typing_matter(self):
        for text in ("הוא אמר 'שלום' והלך", 'הספר "The Tower" יצא', "O'Brien", 'עמ׳ 5–7 — כך', 'ארבע.... נקודות',
                     'שורה  \n  שורה', '5*3**2'):
            self.assertEqual(typography.clean('source', text), text)
        self.assertEqual(typography.clean('**bold**  x', '**מודגש**  א'), '**מודגש**  א')
        with target_languages.use('en'):
            self.assertEqual(typography.clean('source', "it's **fine**..."), "it's **fine**...")

    def test_defects(self):
        self.assertEqual(typography.defects('He lay there.', 'הגוף лежה שם. מאיק וןרושיין.'),
                         [('stray_script', 'лежה'), ('broken_word', 'וןרושיין')])
        self.assertEqual(typography.defects('Слово', 'המילה Слово'), [])
        self.assertEqual(typography.defects('x', 'שָׁלוֹם לכם, אדון. אוּם־כּוּלְת׳וּם'), [])


if __name__ == '__main__':
    unittest.main()
