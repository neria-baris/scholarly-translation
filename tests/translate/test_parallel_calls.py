"""SPEED-1: calls that do not depend on each other run together (offline, fake adapter)."""
import json
import tempfile
import threading
import time
import unittest
import unittest.mock
from pathlib import Path
from types import SimpleNamespace

from scholarly_translation.budget.runtime_controls import ControlStore, RuntimeControlsError
from scholarly_translation.core.work_journal import WorkJournal
from scholarly_translation.models.adapter import TextGenerationResult
from scholarly_translation.translate import chapter_pipeline as pipeline
from scholarly_translation.translate import job_blocks

from translate.test_pipeline_recovery_contract import configuration


class ParallelCallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.store = ControlStore(folder / 'controls.sqlite3')
        self.addCleanup(self.store.close)
        self.journal = WorkJournal(folder / 'journal.sqlite3')
        self.addCleanup(self.journal.close)
        self.sent, self.applied, self.running, self.most = [], [], 0, 0
        self.lock = threading.Lock()

    def factory(self, answer):
        def generate(prompt, model):
            with self.lock:
                self.sent.append(prompt)
                self.running += 1
                self.most = max(self.most, self.running)
            try:
                return answer(prompt, model)
            finally:
                with self.lock:
                    self.running -= 1
        return lambda role, descriptor: SimpleNamespace(generate=generate)

    def run_group(self, prompts, answer, hard=5.0, tail=0.0):
        adapters = self.factory(answer)

        def task(prompt):
            return (lambda store, journal: pipeline._controlled('job', 'translator', 'local-correction', prompt,
                        configuration(), 1000, store, journal, hard, 500, 4096, lambda r: json.loads(r.text),
                        {'p': prompt}, adapters, tail)[0],
                    self.applied.append)
        pipeline._parallel('job', [task(p) for p in prompts], self.store, self.journal)

    @staticmethod
    def good(prompt, model):
        time.sleep(0.02)
        return TextGenerationResult('completed', json.dumps({'p': prompt}), {'input': 10, 'output': 10}, model, 0)

    def test_a_unit_cut_short_or_doubled_is_asked_for_once_more(self):
        sources = {'a': 'word ' * 400, 'b': 'word ' * 400, 'c': 'word ' * 400, 'short': 'a title'}
        full = ('מילה ' * 320).strip()

        def run(job, first, second, sources=sources, by_paragraphs=False):
            structure = {'units': [{'unit_id': uid, 'text': text, 'language': 'en'} for uid, text in sources.items()]}
            answers, asked = [first, second], []

            def answer(prompt, model):
                ids = json.loads(prompt[1:prompt.index(']') + 1])
                asked.append(ids)
                texts = answers.pop(0)
                if prompt.answer_keys:
                    return TextGenerationResult('completed', json.dumps(texts), {'input': 10, 'output': 10}, model, 0)
                return TextGenerationResult('completed', json.dumps([{'unit_id': uid, 'translation': texts[uid],
                    'translation_note': None} for uid in ids]), {'input': 10, 'output': 10}, model, 0)
            with unittest.mock.patch.object(pipeline, 'build_batch_translation_prompt', lambda s, g, ids, *rest, paragraphs=None, again=False:
                                            pipeline.CacheablePrompt('p', json.dumps(list(paragraphs or ids)), paragraphs)), \
                 unittest.mock.patch.object(pipeline.article_layout, 'marked_text', lambda s, unit: unit['text']):
                for _ in range(2):              # the second time reads the saved answers
                    result, _ = pipeline.dispatch_batch_translation(job, structure, {}, list(sources), 'literary',
                        configuration(), self.store, self.journal, 5.0, 500, 4096, 4096, adapter_factory=self.factory(answer),
                        by_paragraphs=by_paragraphs)
            return asked, {uid: item['translation'] for uid, item in result.items()}
        everything = list(sources)
        first = {'a': full[:300], 'b': full, 'c': full * 2, 'short': 'שם'}
        asked, result = run('one', first, {'1.1': full, '2.1': full[:100]})
        self.assertEqual(asked, [everything, ['1.1', '2.1']])
        self.assertEqual(result, {'a': full, 'b': full, 'c': full * 2, 'short': 'שם'})     # c: the first was nearer
        good = dict(first, a=full, c=full)
        self.assertEqual(run('two', good, None), ([everything], good))

        # Paragraphs left out in the middle of a unit whose length is still within the range.
        source = {'d': '\n'.join('word ' * 40 + 'and so\non %d.' % n for n in range(10))}
        lines = ['מילה ' * 35 + 'וכך\nהלאה %d.' % n for n in range(10)]
        cut = '\n'.join(lines[:4] + lines[6:])
        self.assertEqual(pipeline.length_error(source['d'], cut, 'en'), 0)
        asked, result = run('three', {'d': cut}, {'1.%d' % (n + 1): line for n, line in enumerate(lines)}, source)
        self.assertEqual(asked, [['d'], ['1.%d' % n for n in range(1, 11)]])
        self.assertEqual(result, {'d': '\n'.join(lines)})

        # First asked by paragraphs: a field left blank, even in a short unit, sends only that unit again.
        asked, result = run('four', {'1.1': 'כותרת.', '2.1': 'אחת.', '2.2': ''}, {'1.1': 'אחת.', '1.2': 'שתיים.'},
                            {'e': 'A title.', 'f': 'One.\nTwo.'}, by_paragraphs=True)
        self.assertEqual(asked, [['1.1', '2.1', '2.2'], ['1.1', '1.2']])
        self.assertEqual(result, {'e': 'כותרת.', 'f': 'אחת.\nשתיים.'})

    def test_the_end_of_a_run_names_the_units_that_may_lack_text(self):
        source, target = '\n'.join(['word ' * 40 + 'end.'] * 10), '\n'.join(['מילה ' * 33 + 'סוף.'] * 10)
        def unit(text, target):
            return {'source_text': text, 'target_text': target, 'source_language': 'en'}
        lost = target.split('\n', 2)[2]
        job = {'units': [unit(source, target), unit(source, lost), unit('a title', 'שם'), unit(source, target[:300])],
               'review_notes': ['אחר']}
        pipeline._note_missing_text(job)
        self.assertEqual(job['review_notes'], ['אחר', pipeline.MISSING_TEXT_NOTE % '2, 4'])
        self.assertIn('paragraph_count', [f['type'] for f in pipeline._unit_findings(source, lost, 'en')])
        for u in job['units'][1::2]:
            u['target_text'] = target
        pipeline._note_missing_text(job)                       # completed since: the note goes
        self.assertEqual(job['review_notes'], ['אחר'])

    def test_an_answer_by_paragraphs_becomes_one_by_units(self):
        keys = pipeline._paragraphs_of(['one.\ntwo.', 'three.'])
        self.assertEqual(keys, {'1.1': 'one.', '1.2': 'two.', '2.1': 'three.'})
        def read(raw):
            return json.loads(pipeline._units_of_paragraphs(raw, keys, ['a', 'b']))
        self.assertEqual(read('{"1.1": "א", "1.2": "המש"קים", "2.1": "ג"}'), [
            {'unit_id': 'a', 'translation': 'א\nהמש"קים', 'translation_note': None},
            {'unit_id': 'b', 'translation': 'ג', 'translation_note': None}])
        for short in ('{"1.1": "א", "2.1": "ג"}', '{"1.1": "א", "1.2": " ", "2.1": "ג"}'):     # asked for again
            self.assertEqual([item['translation'] for item in read(short)], ['א', 'ג'])
        for wrong in ('{"1.1": "א", "1.2": "ב"', '{"1.1": "א", "3.1": "ב", "2.1": "ג"}',
                      '{"1.1": "א", "1.2": "ב", "1.2": "ב", "2.1": "ג"}', '{"1.2": "ב", "1.1": "א", "2.1": "ג"}'):
            with self.assertRaises(pipeline.ChapterPipelineError):
                read(wrong)

    def test_only_an_epub_whose_lines_are_paragraphs_is_first_asked_by_paragraphs(self):
        epub = {'readings': [{'selected': {'origin': 'digital-text'}}]}
        def asked(structure, *texts):
            with unittest.mock.patch.object(pipeline.article_layout, 'marked_text', lambda s, unit: unit['text']):
                return pipeline._asked_by_paragraphs(structure, [{'text': text} for text in texts])
        self.assertEqual(list(asked(epub, 'A title', 'One.\nTwo.')), ['1.1', '2.1', '2.2'])
        self.assertIsNone(asked(epub, 'A title', 'One.'))                               # nothing to leave out
        self.assertIsNone(asked(epub, 'a line that\nis cut by\nthe page.\nTwo.'))      # lines of a scan
        self.assertIsNone(asked({'readings': [{'selected': {'origin': 'digital'}}]}, 'One.\nTwo.'))

    def test_runs_together_and_applies_in_order(self):
        prompts = ['prompt %d' % i for i in range(40)]
        together = threading.Barrier(2)

        def answer(prompt, model):
            together.wait(20)                                  # each call needs another one beside it
            return self.good(prompt, model)
        self.run_group(prompts, answer)
        self.assertLessEqual(self.most, pipeline.PARALLEL_CALLS)
        self.assertEqual([a['p'] for a in self.applied], prompts)
        self.assertEqual(self.store.status('job')['settled_calls'], 40)
        self.run_group(prompts, self.good)                     # a resume reads the saved answers
        self.assertEqual(len(self.sent), 40)

    def test_a_lost_call_keeps_the_answers_of_its_peers(self):
        barrier = threading.Barrier(3)

        def answer(prompt, model):
            barrier.wait(5)
            if prompt == 'b':
                raise OSError('connection lost')
            time.sleep(0.2)                                    # answered after the loss stopped the job
            return self.good(prompt, model)
        with unittest.mock.patch.object(pipeline, 'PARALLEL_CALLS', 3):
            with self.assertRaises(RuntimeControlsError):
                self.run_group(['a', 'b', 'c', 'd', 'e'], answer)
        self.assertEqual([a['p'] for a in self.applied], ['a', 'c'])
        self.assertEqual(sorted(self.sent), ['a', 'b', 'c'])   # nothing new after the failure
        job = {'job_id': 'job', 'status': 'failed', 'error': 'x', 'settings': {
            'automation': True, 'budget_usd': 5.0, 'model_config': configuration().to_dict()}}
        self.assertEqual(job_blocks.diagnose(job, self.store, self.journal)['kind'], 'unknown_outcome')
        job_blocks.apply_decision(job, self.store, self.journal, 'accept_worst_case_and_retry')
        self.sent, self.applied = [], []
        self.run_group(['a', 'b', 'c', 'd', 'e'], self.good)
        self.assertEqual([a['p'] for a in self.applied], ['a', 'b', 'c', 'd', 'e'])
        self.assertEqual(sorted(self.sent), ['b', 'd', 'e'])   # answered calls are not paid twice

    def test_a_pause_stops_the_waiting_calls_and_keeps_the_running_ones(self):
        def answer(prompt, model):
            with WorkJournal(self.journal.path, create=False) as journal:
                journal.pause('job')
            return self.good(prompt, model)
        with unittest.mock.patch.object(pipeline, 'PARALLEL_CALLS', 2):
            with self.assertRaises(pipeline.PipelinePaused):
                self.run_group([str(i) for i in range(12)], answer)
        self.assertLess(len(self.sent), 12)
        self.assertEqual(len(self.applied), len(self.sent))

    def test_reservations_of_peers_do_not_refuse_a_call_that_fits_alone(self):
        selection, definition = configuration().resolve('translator')
        one = pipeline.PersistentBudget(self.store, 'probe', max_calls=5, hard_list_usd=5.0, stage='x',
            provider=selection.provider, model=selection.model, pricing_provider=definition.provider_type,
            output_cap=4096, call_output_cap=1000).amount('prompt 0')
        self.run_group(['prompt %d' % i for i in range(6)], self.good, hard=one * 2)
        self.assertEqual(sorted(a['p'] for a in self.applied), ['prompt %d' % i for i in range(6)])

    def test_a_call_left_in_flight_by_an_earlier_run_blocks_the_group(self):
        self.run_group(['a'], self.good)
        step = self.journal.job_steps('job')[0]
        self.journal._conn.execute("UPDATE steps SET status='dispatched' WHERE identity=?", (step['identity'],))
        with self.assertRaisesRegex(pipeline.ChapterPipelineError, 'unknown outcome'):
            self.run_group(['b', 'c'], self.good)
        self.assertEqual(self.sent, ['a'])


if __name__ == '__main__':
    unittest.main()
