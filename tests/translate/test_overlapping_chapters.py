"""OVERLAP-1: several chapters in work together (offline, fake adapter)."""
import dataclasses
import json
import re
import tempfile
import threading
import time
import unittest
import unittest.mock
from pathlib import Path

from scholarly_translation.budget.runtime_controls import ControlStore
from scholarly_translation.core.work_journal import WorkJournal
from scholarly_translation.models import timing
from scholarly_translation.models.adapter import TextGenerationResult
from scholarly_translation.translate import chapter_pipeline as pipeline
from scholarly_translation.translate import document_draft as dd
from scholarly_translation.translate import name_table as nt
from scholarly_translation.translate import term_correction
from scholarly_translation.translate.glossary import new_store
from scholarly_translation.translate.translation import TranslationBudgetError

from tests.sources.test_long_docs_input import XHTML, build_epub
from tests.translate.test_names_crossqa_integration import (
    CHAPTER_COUNT, HEBREW, RIGHT, WRONG, NamesCrossQATests as Harness, chapter)


class OverlappingChaptersTests(unittest.TestCase):
    setUpClass, tearDownClass = classmethod(Harness.setUpClass.__func__), classmethod(Harness.tearDownClass.__func__)
    setUp, execute, kinds, prompts, chapter_units = (Harness.setUp, Harness.execute, Harness.kinds, Harness.prompts,
                                                     Harness.chapter_units)

    def job(self, overlap=True, budget=30):
        job = Harness.job(self)
        job['settings'].update({'budget_usd': budget}, **({'overlap_chapters': True} if overlap else {}))
        return job

    def adapters(self, before=lambda kind, prompt: None, finding=False):
        """The harness's answers; ``before`` runs first, ``finding`` lets every review ask for a correction."""
        names = lambda chunk: json.dumps({'names': [{'source': 'Shae', 'hebrew': RIGHT, 'kind': 'character'}],
            'chapters': [{'chapter': int(n), 'outline': 'Outline of %s.' % n,
                          'expressions': [{'source': 'the sea was quiet', 'hebrew': 'הים שקט'}]} for n in chunk]})
        make = Harness.factory(self, names_text=names)
        self.running, self.most, lock = 0, 0, threading.Lock()

        def wrapped(role, descriptor):
            answer = make(role, descriptor).generate

            def generate(prompt, model):
                text = str(prompt)
                kind = ('names' if 'NAME TABLE of a book' in text else 'translate' if 'Translate exactly these units' in text
                        else 'keeper' if 'rolling NOTEBOOK for a book' in text else 'cross' if 'several consecutive chapters'
                        in text else 'correct' if 'Correct ONLY the supplied Hebrew unit' in text else 'qa'
                        if role == 'chapter_qa' else 'review')
                with lock:
                    self.running += 1
                    self.most = max(self.most, self.running)
                try:
                    before(kind, text)
                    if kind == 'review' and finding and WRONG + ' הלכה' in text:
                        self.calls.append((kind, prompt))
                        return TextGenerationResult('completed', 'VERDICT: REVISE\nISSUES:\n1. Severity: MAJOR\n   Source span: '
                            'Shae walked\n   Translation span: %s\n   Problem: name\n   Suggested correction: %s' % (WRONG, RIGHT),
                            {'input': 100, 'output': 10}, model, 0)
                    return answer(prompt, model)
                finally:
                    with lock:
                        self.running -= 1
            return unittest.mock.Mock(generate=generate)
        return wrapped

    @staticmethod
    def chapter_of(prompt):
        return int(re.search(r'harbour in chapter (\d+)', prompt).group(1)) - 1

    def outcome(self, job):
        return [(r['unit_id'], r['order'], r['target_text'], (r['review'] or {}).get('verdict')) for r in job['units']]

    def test_a_chapter_starts_on_the_draft_of_the_one_before_and_ends_in_order(self):
        second_draft = threading.Event()

        def before(kind, prompt):
            if kind == 'translate' and 'harbour in chapter 2' in prompt:
                second_draft.set()
            if kind in ('review', 'qa') and 'harbour in chapter 1.' in prompt:
                self.assertTrue(second_draft.wait(30), 'chapter 2 waited for the reviews of chapter 1')
        job = self.job()
        self.execute(job, self.adapters(before))
        self.assertLessEqual(self.most, pipeline.CALLS_TOGETHER)
        self.assertEqual([r['chapter'] for r in job['notebook_reports']], list(range(CHAPTER_COUNT)))
        self.assertEqual(sum(1 for i in range(CHAPTER_COUNT) if job['chapter_completion'][str(i)]), CHAPTER_COUNT)
        self.assertEqual([w['status'] for w in job['cross_qa']['windows'].values()], ['completed'] * 2)
        self.assertEqual(job['review_notebooks'], {})
        translate = {self.chapter_of(p): p for p in map(str, self.prompts('translate'))}
        # The end of the previous chapter, and an outline in place of its missing notebook update.
        self.assertIn('PREVIOUS_PASSAGE', translate[1])
        self.assertIn(HEBREW, translate[1])
        self.assertIn('- Chapter 1: Outline of 1. Expressions: the sea was quiet = הים שקט', translate[1])
        self.assertNotIn('- Chapter 2:', translate[1])
        self.assertNotIn('PRECEDING_CHAPTERS', translate[0])

        together, self.folder = self.outcome(job), self.folder / 'alone'
        self.folder.mkdir()
        self.calls = []
        alone = self.job(overlap=False)
        self.execute(alone, self.adapters())
        self.assertEqual(together, self.outcome(alone))
        self.assertFalse([p for _, p in self.calls if 'PRECEDING_CHAPTERS' in p or '"chapters"' in p])
        self.assertFalse({'review_notebooks', 'chapter_outlines'} & set(alone))

    def test_a_pause_and_a_resume_pay_for_nothing_twice(self):
        count = [0]

        def before(kind, prompt):
            time.sleep(0.002)
            count[0] += 1
            if count[0] in (12, 30, 48):
                with WorkJournal(self.folder / 'journal.sqlite3', create=False) as journal:
                    journal.pause('names-job')
        job, pauses = self.job(), 0
        while True:
            try:
                self.execute(job, self.adapters(before, finding=True))
                break
            except pipeline.PipelinePaused:
                pauses += 1
                job = json.loads(json.dumps(job))              # as read back from the disk
                with WorkJournal(self.folder / 'journal.sqlite3', create=False) as journal:
                    journal.resume('names-job')
        self.assertEqual(pauses, 3)
        prompts = [str(p) for _, p in self.calls]
        self.assertEqual(len(prompts), len(set(prompts)))
        ids = [r['unit_id'] for r in job['units']]
        self.assertEqual(ids, [uid for group in job['chapter_groups'] for uid in group])
        self.assertTrue(self.prompts('correct'))
        self.assertFalse([r for r in job['units'] if 'Shae walked' in r['source_text'] and WRONG in r['target_text']])

    def test_a_failed_call_stops_the_other_chapters_and_a_retry_finishes(self):
        def before(kind, prompt):
            if kind == 'translate' and 'harbour in chapter 4' in prompt and not failed:
                failed.append(1)
                raise OSError('connection lost')
        failed, job = [], self.job()
        with self.assertRaises(Exception) as raised:
            self.execute(job, self.adapters(before))
        self.assertNotIsInstance(raised.exception, pipeline.PipelinePaused)
        self.assertFalse([p for p in map(str, self.prompts('translate')) if self.chapter_of(p) > 3])
        with ControlStore(self.folder / 'controls.sqlite3') as store, \
                WorkJournal(self.folder / 'journal.sqlite3', create=False) as journal:
            dd.job_blocks.apply_decision(dict(job, status='failed'), store, journal, 'accept_worst_case_and_retry')
        self.execute(job, self.adapters(before))
        self.assertTrue(all(job['chapter_completion'][str(i)] for i in range(CHAPTER_COUNT)))
        prompts = [str(p) for _, p in self.calls]
        self.assertEqual(len(prompts), len(set(prompts)))

    def test_the_smallest_allowed_budget_is_enough(self):
        glossary, units = new_store(), self.structure['units']
        groups = pipeline._job_chapter_groups({}, self.structure, glossary, units, self.config, 'checked', 'literary')
        plans = [pipeline.plan_chapter(self.structure, glossary, [u['unit_id'] for u in group], self.config,
                                       'checked', 'literary', keeper=True, by_paragraphs=True) for group in groups]
        least = pipeline.needed_budget(plans)
        # Every call at its worst is not what a job needs.
        self.assertLess(least, sum(p['conservative_total_ceiling_usd'] for p in plans) / 3)
        job = self.job(budget=least)
        self.execute(job, self.adapters(finding=True))
        self.assertTrue(all(job['chapter_completion'][str(i)] for i in range(CHAPTER_COUNT)))
        self.assertLessEqual(job['estimated_cost_usd'], least)
        # The optional calls had room too.
        self.assertEqual(job['name_table']['status'], 'ready')
        self.assertEqual([w['status'] for w in job['cross_qa']['windows'].values()], ['completed'] * 2)

        short, self.folder = self.job(budget=least - 0.01), self.folder / 'short'
        self.folder.mkdir()
        with self.assertRaises(pipeline.ChapterPipelineError):
            self.execute(short, self.adapters())
        with ControlStore(self.folder / 'controls.sqlite3') as store, WorkJournal(self.folder / 'journal.sqlite3') as journal:
            block = dd.job_blocks.diagnose(dict(short, status='failed', error='exceed the document budget'), store, journal)
        self.assertIn('$%.4f' % least, block['message'])
        self.assertTrue(all(o['value'] >= least for o in block['options'] if o.get('value')))

    def test_a_job_dearer_than_planned_stops_inside_its_budget_and_goes_on_after_a_raise(self):
        def dear(role, descriptor, make=self.adapters(finding=True)):
            answer = make(role, descriptor).generate
            return unittest.mock.Mock(generate=lambda prompt, model: dataclasses.replace(
                answer(prompt, model), token_usage={'input': len(str(prompt)) // 4, 'output': 300}))
        job, budget, stops = self.job(budget=0.1), 0.1, 0
        with unittest.mock.patch.object(pipeline, 'PLAN_MARGIN', 0.01):
            while True:
                try:
                    self.execute(job, dear)
                    break
                except (pipeline.ChapterPipelineError, TranslationBudgetError):
                    stops += 1
                    self.assertLess(stops, 60)
                    self.assertLessEqual(job.get('estimated_cost_usd') or 0.0, budget)
                    budget = job['settings']['budget_usd'] = budget + 0.05
                    with ControlStore(self.folder / 'controls.sqlite3') as store:
                        if dd.job_blocks.store_has_task(store, 'names-job'):
                            store.user_raise_limits('names-job', hard_list_usd=budget)
        self.assertGreater(stops, 1)
        self.assertTrue(all(job['chapter_completion'][str(i)] for i in range(CHAPTER_COUNT)))
        prompts = [str(p) for _, p in self.calls]
        self.assertEqual(len(prompts), len(set(prompts)))

    def test_no_room_beside_the_others_finishes_one_chapter_alone(self):
        real, refused = pipeline._call_slot, []

        @pipeline.contextlib.contextmanager
        def slot(job_id, journal):
            if pipeline._TOGETHER.get() and pipeline._HOLDS_TURN.get() and len(refused) < 3:
                refused.append(1)
                raise pipeline._NoRoomTogether('full')
            with real(job_id, journal):
                yield
        job = self.job()
        with unittest.mock.patch.object(pipeline, '_call_slot', slot):
            self.execute(job, self.adapters())
        self.assertEqual(len(refused), 3)
        self.assertTrue(all(job['chapter_completion'][str(i)] for i in range(CHAPTER_COUNT)))

    def test_outlines_are_optional_and_bounded(self):
        self.assertEqual(nt.parse_outlines('no json'), {})
        self.assertEqual(nt.parse_outlines('{"names": []}'), {})
        rows = [{'chapter': 2, 'outline': 'x' * 900, 'expressions': [{'source': 'a', 'hebrew': 'א'}] * 30},
                {'chapter': '3', 'outline': 'y'}, {'chapter': 0, 'outline': 'z'}, 7]
        parsed = nt.parse_outlines(json.dumps({'names': [], 'chapters': rows}))
        self.assertEqual(list(parsed), ['1'])
        self.assertEqual((len(parsed['1']['outline']), len(parsed['1']['expressions'])), (nt.MAX_OUTLINE, nt.MAX_EXPRESSIONS))

    def test_a_term_fix_renews_the_notebook_of_unfinished_reviews(self):
        job = {'chapter_groups': [['a'], ['b']], 'chapter_completion': {'0': True}, 'units': [{'unit_id': 'b'}],
               'review_notebooks': {'1': {}}}
        term_correction._refresh_pending_contexts(job)
        self.assertEqual(job['review_notebooks'], {})


class OverlapSettingTests(unittest.TestCase):
    def test_the_choice_is_saved_only_when_made_with_a_configured_model(self):
        from tests.translate.test_lit_notebook_integration import config_dict
        base = {'model': 'configured', 'model_config': config_dict(), 'budget_usd': 3, 'quality': 'checked'}
        self.assertNotIn('overlap_chapters', dd.validate_settings(base))
        self.assertIs(dd.validate_settings(dict(base, overlap_chapters=True))['overlap_chapters'], True)
        self.assertNotIn('overlap_chapters', dd.validate_settings({'overlap_chapters': True}))
        with self.assertRaises(dd.DocumentDraftError):
            dd.validate_settings(dict(base, overlap_chapters='yes'))

    def test_the_estimate_follows_the_choice_from_four_chapters(self):
        from tests.translate.test_lit_notebook_integration import config_dict
        base = {'model': 'configured', 'model_config': config_dict(), 'budget_usd': 90, 'quality': 'checked', 'language': 'en'}
        with tempfile.TemporaryDirectory() as folder:
            for chapters, share in ((3, 1), (4, timing.OVERLAP_TIME_SHARE / timing.PARALLEL_TIME_SHARE)):
                book = Path(folder) / ('%d.epub' % chapters)
                book.write_bytes(build_epub([('c%d.xhtml' % i, XHTML % chapter(i + 1)) for i in range(chapters)]))
                jobs = dd.DocumentJobs(Path(folder) / 'jobs')
                plain, overlap = (jobs.preview(book, dict(base, **extra)) for extra in ({}, {'overlap_chapters': True}))
                self.assertAlmostEqual(overlap['expected_total_seconds'], plain['expected_total_seconds'] * share)
                self.assertEqual(overlap['expected_total_cost_usd'], plain['expected_total_cost_usd'])


if __name__ == '__main__':
    unittest.main()
