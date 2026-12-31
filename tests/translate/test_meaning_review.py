"""MEANING-REVIEW: a stronger model's first review, corrections by anchor without a model, and names
corrected once for the whole book. Offline: mock adapters only."""
import json
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from scholarly_translation.models.adapter import TextGenerationResult
from scholarly_translation.models.config import ModelConfiguration
from scholarly_translation.translate import chapter_pipeline as pipeline
from scholarly_translation.translate import document_draft as dd
from scholarly_translation.translate import name_table as nt

from tests.sources.test_long_docs_input import XHTML, build_epub
from tests.translate.test_lit_notebook_integration import config_dict
from tests.translate import test_names_crossqa_integration as names_crossqa      # the module: its own tests run there
from tests.translate.test_names_crossqa_integration import WRONG, chapter

NEW = 'שאי'
SETTINGS = {'model': 'configured', 'model_config': config_dict(), 'budget_usd': 90, 'quality': 'checked', 'language': 'en'}


def issue(source, span, correction, number=1):
    return ('%d. Severity: MAJOR\n   Source span: %s\n   Translation span: %s\n   Problem: wrong\n'
            '   Suggested correction: %s\n' % (number, source, span, correction))


class MeaningReviewTests(unittest.TestCase):
    Harness = names_crossqa.NamesCrossQATests
    tearDownClass, setUp = classmethod(Harness.tearDownClass.__func__), Harness.setUp
    execute, kinds, prompts, job = Harness.execute, Harness.kinds, Harness.prompts, Harness.job

    @classmethod
    def setUpClass(cls):
        scratch = Path(__file__).resolve().parents[2] / 'outputs'
        scratch.mkdir(exist_ok=True)
        cls.temp = tempfile.TemporaryDirectory(dir=scratch)
        cls.book = Path(cls.temp.name) / 'two.epub'
        cls.book.write_bytes(build_epub([('c%d.xhtml' % i, XHTML % chapter(i + 1)) for i in range(2)]))
        cls.structure = dd.extract_structure(cls.book, 'en')

    def adapters(self, reviews, kind='character'):
        names = json.dumps({'names': [{'source': 'Shae', 'hebrew': WRONG, 'kind': kind, 'gender': 'female'}]})
        make = self.Harness.factory(self, names_text=names, cross_issue_window=99)

        def wrapped(role, descriptor):
            adapter, answer = make(role, descriptor), make(role, descriptor).generate

            def generate(prompt, model):
                result, text = answer(prompt, model), str(prompt)
                if ('review', text) in self.calls:      # not calls[-1]: the requests run in parallel
                    self.calls[self.calls.index(('review', text))] = (role, text)
                if role == pipeline.MEANING_ROLE:
                    return TextGenerationResult('completed', 'VERDICT: REVISE\nISSUES:\n' + reviews, result.token_usage, model, 0)
                return result
            adapter.generate = generate
            return adapter
        return wrapped

    def reviewed(self, kind):
        self.config = ModelConfiguration.from_dict(dd.validate_settings(dict(SETTINGS, meaning_review=True))['model_config'])
        job = self.job()
        job['settings']['meaning_review'] = True
        self.execute(job, self.adapters(issue('walked home', 'הלכה הביתה', 'צעדה הביתה') + issue('Shae', WRONG, NEW, 2), kind))
        return job, [u for u in job['units'] if 'Shae' in u['source_text']], next(
            e for e in job['name_table']['entries'] if e['source'] == 'Shae')

    def test_remarks_are_corrected_in_place_and_a_persons_name_is_only_suggested(self):
        job, named, entry = self.reviewed('character')
        self.assertGreaterEqual(len(named), 2)
        for unit in named:
            self.assertIn(WRONG + ' צעדה הביתה', unit['target_text'])
        self.assertEqual(entry['hebrew'], WRONG)
        self.assertIn(pipeline.NAME_SUGGESTED_NOTE % (NEW, WRONG), job['review_notes'])
        self.assertNotIn('correct', self.kinds())            # nothing was left for the translator
        first, again = self.prompts(pipeline.MEANING_ROLE), self.prompts('semantic_reviewer')
        self.assertTrue(first and all('MEANING CHECK' in p for p in first))
        self.assertTrue(again and not any('MEANING CHECK' in p for p in again))   # the recheck is the usual reviewer's

    def test_a_title_is_corrected_once_in_the_whole_book(self):
        job, named, entry = self.reviewed('title')
        self.assertEqual(entry['hebrew'], NEW)
        self.assertIn(pipeline.NAME_CORRECTED_NOTE % (WRONG, NEW), job['review_notes'])
        self.assertFalse([e for e in job.get('exceptions', []) if e['type'] == 'qa_note_retained'])
        self.assertEqual(self.kinds().count('correct'), len(named))        # the translator inflects it in every unit
        for unit in named:
            self.assertNotIn(WRONG, unit['target_text'])
        # A form the user set is never changed.
        entry.update(hebrew=WRONG, origin='human')
        pipeline._correct_names(job)
        self.assertEqual(entry['hebrew'], WRONG)

    def test_a_book_without_the_choice_is_reviewed_as_before(self):
        job = self.job()
        self.execute(job, self.adapters(''))
        self.assertEqual(self.prompts(pipeline.MEANING_ROLE), [])
        self.assertFalse(any('MEANING CHECK' in p for _, p in self.calls))

    def test_the_choice_is_saved_and_priced(self):
        plain, meaning = dd.validate_settings(SETTINGS), dd.validate_settings(dict(SETTINGS, meaning_review=True))
        self.assertNotIn(pipeline.MEANING_ROLE, plain['model_config']['models'])
        self.assertIs(meaning['meaning_review'], True)
        self.assertEqual(dd.validate_settings(meaning), meaning)
        for other in ({'meaning_review': True, 'quality': 'fast'}, {}):
            self.assertNotIn('meaning_review', dd.validate_settings(dict(SETTINGS, **other)))
        with self.assertRaises(dd.DocumentDraftError):
            dd.validate_settings(dict(SETTINGS, meaning_review='yes'))
        with tempfile.TemporaryDirectory() as folder:
            jobs = dd.DocumentJobs(Path(folder))
            before, after = (jobs.preview(self.book, dict(SETTINGS, **extra)) for extra in ({}, {'meaning_review': True}))
        self.assertGreater(after['expected_total_cost_usd'], before['expected_total_cost_usd'])
        self.assertIn(pipeline.MEANING_ROLE, after['chapters'][0]['role_usage'])


class AnchorTests(unittest.TestCase):
    def corrected(self, text, *rows):
        issues = [{'severity': 'MAJOR', 'source_span': 's', 'translation_span': span, 'problem': 'p',
                   'suggested_correction': new} for span, new in rows]
        record = {'unit_id': 'u', 'source_text': 'source', 'source_language': 'en', 'target_text': text,
                  'target_versions': [], 'review': {'issues': issues}}
        job = {'revision': 0, 'units': [record], 'settings': {}}
        left, _ = pipeline._apply_anchored(job, record, issues, set(), {'units': []}, None)
        return record, [i['translation_span'] for i in left]

    def test_only_an_unambiguous_span_is_replaced(self):
        with unittest.mock.patch.object(pipeline, '_unit_findings', return_value=[]):
            record, left = self.corrected('הוא ראה להקות של דגים, והדגים ראו אותו.',
                                          ('של דגים', 'של שחפים'), ('דגים', 'שחפים'), ('ראו אותו', 'הביטו בו'))
            self.assertEqual(record['target_text'], 'הוא ראה להקות של שחפים, והדגים הביטו בו.')
            self.assertEqual(record['target_versions'][0]['text'], 'הוא ראה להקות של דגים, והדגים ראו אותו.')
            for text, span in (('מט, אמר. מט!', 'מט'), ('הספרים נפלו', 'ספר'), ('אין כאן דבר', 'חסר')):
                record, left = self.corrected(text, (span, 'שח'))
                self.assertEqual((record['target_text'], left), (text, [span]))
            record, left = self.corrected('״בוא,״ אמר.', ('בוא,״ אמר', 'לך, ענה'))    # it would leave a quotation open
            self.assertEqual(left, ['בוא,״ אמר'])
            record, left = self.corrected('הלך והסוס נפל', ('סוס', 'חמור'))     # a prefix letter is not another word
            self.assertEqual((record['target_text'], left), ('הלך והחמור נפל', []))

    def test_the_quotation_marks_of_the_text_stay_and_are_no_reason_to_ask_a_model(self):
        with unittest.mock.patch.object(pipeline, '_unit_findings', return_value=[]):
            record, left = self.corrected('״מה חשבת?״ אמר. ״בוא!״', ('״מה חשבת?״', '— מה אתה מעלה בדעתך?'), ('בוא!״', 'לך!'))
            self.assertEqual((record['target_text'], left), ('״מה אתה מעלה בדעתך?״ אמר. ״לך!״', []))
            record, left = self.corrected('״הוא שלח אותך?״ אמר.', ('״הוא שלח אותך?״', '— הוא שלח אותך?'))
            self.assertEqual((record['target_text'], left, record['target_versions']), ('״הוא שלח אותך?״ אמר.', [], []))

    def test_words_that_a_model_left_out_of_its_correction_are_put_back(self):
        before = '״מה יש לי להפסיד?״ לחש בחיוך כואב. ״הוא שלח אותך.״ הספר נפל, והיא ראתה את הכלב הגדול.'
        keep = lambda after, *spans: pipeline._keep_words(before, after, [{'translation_span': s} for s in spans])
        fixed = before.replace('שלח', 'שיגר')
        self.assertEqual(keep('״מה יש לי להפסיד? — הוא שיגר אותך.״ הספר נפל, והיא ראתה את הכלב הגדול.', 'שלח'), fixed)
        self.assertEqual(keep(fixed.replace(' והיא ראתה את הכלב הגדול', ''), 'שלח'), fixed)            # the end of the unit
        for after, span in ((before.replace(' לחש בחיוך כואב', ''), 'לחש בחיוך כואב'),                  # what was asked for
                            (before.replace('את הכלב', 'כלב'), 'הכלב'), (before.replace('הספר נפל', 'נפל הספר'), 'שלח'),
                            (before.replace('שלח', 'שיגר'), 'שילח')):
            self.assertEqual(keep(after, span), after)

    def test_quotation_marks_that_a_model_left_out_of_its_correction_are_put_back(self):
        before = '\u05f4השמירה מאורגנת?\u05f4 שאל דן.\n\n\u05f4לא,\u05f4 ענתה. \u05f4הרי זו נקודת המפנה. תשקול?\u05f4\n\nהוא הלך.'
        self.assertEqual(pipeline._keep_quotes(before, '— השמירה מאורגנת היטב? שאל דן.\n\n— לא, ענתה. האין זו נקודת המפנה. תשקול?\n\nהוא הלך.'),
                         before.replace('מאורגנת', 'מאורגנת היטב').replace('הרי', 'האין'))
        for after in (before.replace(',\u05f4 ענתה. \u05f4הרי', ' הרי'),               # the words between them were taken out
                      before.replace('לא,\u05f4', 'לא!\u05f4'), before + ' \u05f4כן.\u05f4'):
            self.assertEqual(pipeline._keep_quotes(before, after), after)
        self.assertEqual(pipeline._keep_quotes('\u05f4המסע הזה הותיר אותי כואב,\u05f4 השיב קול.', '\u05f4הגוף תפוס מהמסע הזה, השיב קול.'),
                         '\u05f4הגוף תפוס מהמסע הזה,\u05f4 השיב קול.')       # one mark lost beside deleted words

    def test_a_remark_on_a_bound_name_is_told_from_a_remark_on_a_sentence(self):
        table = {'entries': [{'source': "L'autoursier", 'aliases': [], 'hebrew': 'צייד העקבים', 'kind': 'title', 'origin': 'prepass'}]}
        remark = lambda source, span, new: {'source_span': source, 'translation_span': span, 'suggested_correction': new}
        self.assertEqual(nt.renames(table, remark("l'autoursier", 'צייד העקבים', 'מאלף הנצים'))[1], 'מאלף הנצים')
        self.assertEqual(nt.renames(table, remark("autoursier", 'לצייד העקבים', 'למאלף הנצים'))[1], 'מאלף הנצים')
        shae = {'entries': [{'source': 'Kaul Shae', 'aliases': ['Shae'], 'hebrew': 'קול שיי', 'kind': 'character', 'origin': 'prepass'}]}
        for source, span, new in (('Shae left', 'שיי הלכה', 'שאי הלכה'), ('Kaul Shae', 'לקול שיי', 'לקול שאי')):
            self.assertTrue(nt.alters_name(shae, remark(source, span, new)))      # first or full name, in one unit only
        self.assertFalse(nt.alters_name(shae, remark('Shae left', 'שיי הלכה', 'שיי עזבה')))
        inn, _ = nt.merge_names(nt.new_table(), [{'source': 'Aux Armes d’Arches', 'hebrew': 'כלי הנשק של ארש',
                                                  'aliases': ['Les Armes d’Arches'], 'kind': 'place'}], 0, 'prepass')
        self.assertTrue(nt.alters_name(inn, remark('Armes d’Arches', 'כלי הנשק של ארש', 'סמל ארש')))    # part of the name
        self.assertTrue(nt.alters_name(inn, remark('je vis les Armes d’Arches', 'ראיתי את כלי הנשק של ארש', 'ראיתי את סמל ארש')))
        self.assertIsNone(nt.renames(table, remark("l'autoursier est parti", 'צייד העקבים הלך', 'צייד העקבים יצא')))
        self.assertIsNone(nt.renames(table, remark("l'autoursier", 'צייד העקבים', 'צייד העקבים הזקן')))


if __name__ == '__main__':
    unittest.main()
