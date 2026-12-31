"""TRANSLATION-LOGIC D: correcting a name or a term inside a book (pure part, offline)."""
import copy
import unittest

from scholarly_translation.translate import book_notebook as bn
from scholarly_translation.translate import chapter_pipeline as pipeline
from scholarly_translation.translate import name_table as nt
from scholarly_translation.translate import term_correction as tc


def unit(uid, source, target, **extra):
    return dict({'unit_id': uid, 'source_text': source, 'target_text': target, 'source_language': 'en',
                 'target_versions': [], 'review': {'status': 'completed'}, 'findings': []}, **extra)


def book(units, names=(), ops=()):
    table, _ = nt.merge_names(nt.new_table(), list(names), 0, 'prepass')
    notebook = bn.new_notebook('d')
    for op in ops:
        notebook, _ = bn.apply_keeper_response(notebook, '{"ops": [%s]}' % op, 0)
    return {'job_id': 'j', 'revision': 3, 'settings': {'automation': True}, 'units': units, 'name_table': table,
            'book_notebook': notebook, 'status': 'completed'}


SENLIN = {'source': 'Thomas Senlin', 'aliases': ['Senlin', 'Tom'], 'hebrew': 'תומס סנלין', 'kind': 'character',
          'gender': 'male'}


class NameTests(unittest.TestCase):
    def replace(self, old, new, text, others=()):
        return tc._replacer(old, new, set(others))(text)[0]

    def test_whole_words_prefixes_and_niqqud(self):
        for text, expected in (('שאי הלכה.', 'שיי הלכה.'), ('ולשאי אמר', 'ולשיי אמר'), ('שֵׁאי ישבה', 'שיי ישבה'),
                               ('בית־שאי', 'בית־שיי'), ('ראשאי', 'ראשאי'), ('שאינו כאן', 'שאינו כאן')):
            self.assertEqual(self.replace('שאי', 'שיי', text), expected)
        self.assertEqual(self.replace("ג'ון", 'יוחנן', "ג׳ון, ולג'ון"), 'יוחנן, וליוחנן')
        self.assertEqual(self.replace('ון', 'דן', 'לוון ולון'), 'לדן ולדן')      # a vav is doubled after a prefix
        self.assertEqual(self.replace('דן', 'ון', 'לדן ודן'), 'לוון וון')        # ... and added when it is needed
        self.assertEqual(self.replace('רון', 'דן', 'שרון ורון', ['שרון']), 'שרון ודן')   # another name, no prefix

    def test_surname_alone_is_corrected_too_unless_shared(self):
        self.assertEqual(self.replace('תומס סנלין', 'תומס סנלן', 'תומס סנלין קם. סנלין רץ.'), 'תומס סנלן קם. סנלן רץ.')
        self.assertEqual(self.replace('תומס סנלין', 'תומס סנלן', 'סנלין רץ.', ['סנלין']), 'סנלין רץ.')

    def test_surname_of_a_family_changes_once_the_other_names_are_corrected(self):
        marya = {'source': 'Marya Senlin', 'aliases': ['Marya'], 'hebrew': 'מריה סנלין', 'kind': 'character'}
        job = book([unit('a', 'Senlin met Marya Senlin.', 'סנלין פגש את מריה סנלין.')], [SENLIN, marya])
        plan = tc.plan_correction(job, 'Thomas Senlin', 'תומס סנלן')
        self.assertEqual((plan['changes'], plan['shared']), ([], {'words': ['סנלין'], 'sources': ['Marya Senlin']}))
        tc.apply_correction(job, tc.plan_correction(job, 'Marya Senlin', 'מריה סנלן'))
        self.assertEqual(job['units'][0]['target_text'], 'סנלין פגש את מריה סנלן.')
        plan = tc.plan_correction(job, 'Thomas Senlin', 'תומס סנלן')
        self.assertEqual(plan['shared']['words'], [])
        tc.apply_correction(job, plan)
        self.assertEqual(job['units'][0]['target_text'], 'סנלן פגש את מריה סנלן.')

    def test_a_name_that_is_also_an_ordinary_word_is_never_replaced_as_text(self):
        ze = {'source': 'Zé', 'aliases': [], 'hebrew': 'זה', 'kind': 'character'}
        nebbe = {'source': 'Di Nebbé', 'aliases': ['Nebbé'], 'hebrew': 'די נבה', 'kind': 'character'}
        plain = [unit('p%d' % i, 'It was enough.', 'זה היה די והותר.') for i in range(3)]
        job = book([unit('a', 'Zé ran. It was late.', 'זה רץ. זה היה מאוחר.'),
                    unit('b', 'Di Nebbé had enough.', 'לדי נבה היה די.')] + plain, [ze, nebbe],
                   ['{"op": "add", "tags": ["character"], "title": "זה", "note": "זה איש מהיר", "match_terms": ["Zé"]}'])
        plan = tc.plan_correction(job, 'Zé', 'זֵה')
        self.assertEqual((plan['mode'], [c['unit_id'] for c in plan['changes']]), ('model', ['a']))
        self.assertIn('also an ordinary word', tc.correction_issue(plan)['problem'])
        before = [r['target_text'] for r in job['units']]
        tc.apply_correction(job, plan)
        self.assertEqual([r['target_text'] for r in job['units']], before)      # the translator does it, unit by unit
        entry = job['book_notebook']['entries'][0]
        self.assertEqual((entry['title'], entry['note'], entry['origin']), ('זֵה', 'זה איש מהיר', 'model'))
        self.assertIn('→ זֵה [', nt.render_names(job['name_table']))             # shown with its vowel points
        # In a longer name only the ordinary word is left alone.
        plan = tc.plan_correction(job, 'Di Nebbé', 'דה נבא')
        self.assertEqual((plan['mode'], plan['ordinary']), ('text', ['די']))
        tc.apply_correction(job, plan)
        self.assertEqual(job['units'][1]['target_text'], 'לדה נבא היה די.')

    def test_preview_changes_nothing_and_apply_keeps_the_earlier_text(self):
        job = book([unit('a', 'Senlin ran.', 'סנלין רץ.'), unit('b', 'The sea.', 'סנלין'),
                    unit('c', 'Senlin sat.', 'סנלין ישב.', human_edited=True)], [SENLIN],
                   ['{"op": "add", "tags": ["character"], "title": "תומס סנלין", "note": "סנלין מנומס", '
                    '"match_terms": ["Senlin"]}'])
        job['book_notebook']['story_so_far'] = 'סנלין מחפש.'
        before = copy.deepcopy(job)
        plan = tc.plan_correction(job, 'Thomas Senlin', 'תומס סנלן')
        self.assertEqual(job, before)
        self.assertEqual((plan['mode'], [c['unit_id'] for c in plan['changes']]), ('text', ['a']))
        self.assertEqual([c['unit_id'] for c in plan['edited_by_hand']], ['c'])
        tc.apply_correction(job, plan)
        self.assertEqual([r['target_text'] for r in job['units']], ['סנלן רץ.', 'סנלין', 'סנלין ישב.'])
        self.assertEqual(job['units'][0]['target_versions'], [{'text': 'סנלין רץ.', 'reason': 'term_correction'}])
        self.assertIn('תומס סנלן', nt.render_names(job['name_table']))
        entry = job['book_notebook']['entries'][0]
        self.assertEqual((entry['title'], entry['note'], entry['origin']), ('תומס סנלן', 'סנלן מנומס', 'model'))
        self.assertEqual(job['book_notebook']['story_so_far'], 'סנלן מחפש.')
        self.assertEqual(job['revision'], 4)
        self.assertNotIn('term_corrections', job)
        # The model can no longer change the form the user set.
        table, report = nt.merge_names(job['name_table'], [dict(SENLIN, source='Tom')], 9, 'keeper')
        self.assertEqual(report['added'], [])

    def test_review_of_a_unit_corrected_before_it_reads_the_new_text(self):
        job = book([unit('a', 'Senlin ran.', 'סנלין רץ.', review=None)], [SENLIN])
        tc.apply_correction(job, tc.plan_correction(job, 'Thomas Senlin', 'תומס סנלן'))
        self.assertEqual(pipeline._text_at_review(job['units'][0]), 'סנלן רץ.')

    def test_chapters_not_started_get_the_corrected_form(self):
        job = book([unit('a', 'Senlin ran.', 'סנלין רץ.')], [SENLIN])
        job.update(chapter_groups=[['a'], ['b'], ['c']], chapter_completion={'0': True}, automation_qa={},
                   chapter_contexts={'0': 'x', '1': 'old names'}, qa_notebooks={'0': 'x', '1': 'old names'})
        tc.apply_correction(job, tc.plan_correction(job, 'Thomas Senlin', 'תומס סנלן'))
        self.assertEqual((job['chapter_contexts'], job['qa_notebooks']), ({'0': 'x'}, {'0': 'x'}))

    def test_refusals(self):
        job = book([], [SENLIN, {'source': 'Edith', 'hebrew': 'אדית', 'kind': 'character'}])
        for source, target in (('Thomas Senlin', 'תומס סנלין'), ('Tom', 'טום'), ('Edith', 'Edith'), ('', 'א'), ('x', None)):
            with self.assertRaises(tc.TermCorrectionError):
                tc.plan_correction(job, source, target)
        self.assertEqual(tc.plan_correction(job, 'Edith', 'תומס סנלין')['same_as'], 'Thomas Senlin')
        with self.assertRaises(tc.TermCorrectionError):
            tc.plan_correction({'settings': {}, 'units': []}, 'Edith', 'עדית')


class TermTests(unittest.TestCase):
    def test_term_is_queued_for_the_model_not_replaced(self):
        mind = {'source': 'mind', 'hebrew': 'שכל', 'kind': 'term'}
        job = book([unit('a', 'The mind is free.', 'השכל חופשי.'), unit('b', 'The mind.', 'התודעה.'),
                    unit('c', 'No such word.', 'אין.')], [mind])
        plan = tc.plan_correction(job, 'mind', 'תודעה')
        self.assertEqual((plan['mode'], [c['unit_id'] for c in plan['changes']]), ('model', ['a']))
        tc.apply_correction(job, plan)
        self.assertEqual(job['units'][0]['target_text'], 'השכל חופשי.')
        [row] = job['term_corrections']
        self.assertEqual((row['unit_ids'], row['issue']['suggested_correction']), (['a'], 'תודעה'))
        self.assertEqual(bn.user_terms(job['book_notebook']), [(['mind'], 'תודעה')])
        # Changing one's mind before the model ran replaces the request.
        tc.apply_correction(job, tc.plan_correction(job, 'mind', 'נפש'))
        self.assertEqual([r['issue']['suggested_correction'] for r in job['term_corrections']], ['נפש'])


if __name__ == '__main__':
    unittest.main()
