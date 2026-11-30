import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(os.environ.get('COMPANY_EVIDENCE_SCRIPT',
              str(Path(__file__).resolve().parents[1] / 'ai-company/scripts/company_evidence.py')))
TEST_ROOT = Path(os.environ.get('COMPANY_EVIDENCE_TEST_ROOT', str(Path(__file__).parent)))


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix='evidence-case-', dir=TEST_ROOT)
        self.other = tempfile.TemporaryDirectory(prefix='evidence-outside-', dir=TEST_ROOT)
        self.addCleanup(self.directory.cleanup)
        self.addCleanup(self.other.cleanup)
        self.root = Path(self.directory.name).resolve()
        self.outside = Path(self.other.name).resolve()
        (self.root / 'a.txt').write_text('alpha')
        (self.root / 'b.txt').write_text('beta')

    def run_tool(self, command, *args, expected=0):
        argv = [sys.executable, '-B', str(SCRIPT), command]
        if command != 'policy':
            argv += ['--root', str(self.root)]
        result = subprocess.run(argv + list(args), capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)
        return result

    def snapshot(self, output='before.json', files=('a.txt', 'b.txt')):
        return self.run_tool('snapshot', '--files', *files, '--output', output)

    def load(self, name):
        return json.loads((self.root / name).read_text())

    def test_snapshot_detects_content_change(self):
        result = self.snapshot()
        self.assertLess(len(result.stdout), 500)
        before = (self.root / 'before.json').read_bytes()
        self.run_tool('verify', '--manifest', 'before.json', '--output', 'pass.json')
        self.assertTrue(self.load('pass.json')['ok'])
        (self.root / 'a.txt').write_text('changed')
        self.run_tool('verify', '--manifest', 'before.json', '--output', 'fail.json', expected=1)
        self.assertEqual([x['path'] for x in self.load('fail.json')['changes']], ['a.txt'])
        self.assertEqual((self.root / 'before.json').read_bytes(), before)

    def test_detects_mode_change(self):
        os.chmod(self.root / 'a.txt', 0o644)
        self.snapshot()
        os.chmod(self.root / 'a.txt', 0o600)
        self.run_tool('verify', '--manifest', 'before.json', '--output', 'mode.json', expected=1)
        self.assertEqual(self.load('mode.json')['changes'][0]['actual']['mode'], 0o600)

    def test_compare_added_removed_and_changed(self):
        self.snapshot()
        (self.root / 'a.txt').write_text('changed')
        (self.root / 'c.txt').write_text('new')
        self.snapshot('after.json', ('a.txt', 'c.txt'))
        self.run_tool('compare', '--before', 'before.json', '--after', 'after.json', '--output', 'diff.json')
        diff = self.load('diff.json')
        self.assertEqual(diff['added'], ['c.txt'])
        self.assertEqual(diff['removed'], ['b.txt'])
        self.assertEqual(diff['changed'], ['a.txt'])

    def test_existing_receipt_never_overwritten(self):
        self.snapshot()
        p = self.root / 'before.json'
        before = (p.read_bytes(), p.stat().st_mtime_ns)
        self.run_tool('snapshot', '--files', 'a.txt', '--output', 'before.json', expected=2)
        self.assertEqual((p.read_bytes(), p.stat().st_mtime_ns), before)
        self.assertEqual(list(self.root.glob('.*.tmp')), [])

    def test_source_symlink_and_symlink_parent_rejected(self):
        (self.outside / 'external.txt').write_text('external')
        (self.root / 'file-link').symlink_to(self.outside / 'external.txt')
        (self.root / 'dir-link').symlink_to(self.outside, target_is_directory=True)
        for source in ('file-link', 'dir-link/external.txt'):
            with self.subTest(source=source):
                self.run_tool('snapshot', '--files', source, '--output', 'unsafe.json', expected=2)
                self.assertFalse((self.root / 'unsafe.json').exists())
        self.assertEqual((self.outside / 'external.txt').read_text(), 'external')

    def test_output_escape_and_symlinks_rejected(self):
        (self.outside / 'kept.txt').write_text('kept')
        (self.root / 'dir-link').symlink_to(self.outside, target_is_directory=True)
        (self.root / 'file-link').symlink_to(self.outside / 'kept.txt')
        names = ['../escape.json', str(self.outside / 'escape.json'),
                 'dir-link/escape.json', 'file-link', 'a\\b.json']
        for output in names:
            with self.subTest(output=output):
                self.run_tool('snapshot', '--files', 'a.txt', '--output', output, expected=2)
        self.assertEqual(sorted(p.name for p in self.outside.iterdir()), ['kept.txt'])
        self.assertEqual((self.outside / 'kept.txt').read_text(), 'kept')

    def test_input_traversal_and_incomplete_snapshot_leave_no_receipt(self):
        for name in ['../external.txt', str(self.root / 'a.txt'), 'missing.txt']:
            self.run_tool('snapshot', '--files', 'a.txt', name, '--output', 'partial.json', expected=2)
            self.assertFalse((self.root / 'partial.json').exists())
        self.assertEqual(list(self.root.glob('.*.tmp')), [])

    def test_manifest_rejects_invalid_records_and_root(self):
        self.snapshot()
        original = self.load('before.json')
        for mutation in ['duplicate', 'root', 'bool-size', 'bad-sha', 'traversal']:
            value = json.loads(json.dumps(original))
            if mutation == 'duplicate': value['files'].append(value['files'][0])
            elif mutation == 'root': value['root'] = str(self.outside)
            elif mutation == 'bool-size': value['files'][0]['bytes'] = True
            elif mutation == 'bad-sha': value['files'][0]['sha256'] = 'no'
            else: value['files'][0]['path'] = '../outside'
            (self.root / 'invalid.json').write_text(json.dumps(value))
            self.run_tool('verify', '--manifest', 'invalid.json', '--output', 'invalid-result.json', expected=2)
            self.assertFalse((self.root / 'invalid-result.json').exists())

    def test_duplicate_json_key_rejected(self):
        (self.root / 'invalid.json').write_text('{"schema":"a","schema":"b"}')
        self.run_tool('verify', '--manifest', 'invalid.json', '--output', 'duplicate.json', expected=2)
        self.assertFalse((self.root / 'duplicate.json').exists())

    def test_metrics_deduplicates_without_adding_reasoning_twice(self):
        first = dict(provider='claude', native='one', response_id='r1', input=100,
                     cached_input=80, cache_creation=20, output=10, reasoning=4)
        second = dict(provider='codex', native='two', response_id='r2', input=40,
                      cached_input=0, output=2)
        (self.root / 'usage.jsonl').write_text('\n'.join(json.dumps(x) for x in [first, first, second]))
        self.run_tool('metrics', '--ledger', 'usage.jsonl', '--output', 'metrics.json')
        value = self.load('metrics.json')
        self.assertEqual((value['requests'], value['input'], value['cached_input'],
                          value['noncached_input'], value['output'], value['reasoning'], value['total']),
                         (2, 140, 80, 60, 12, 4, 152))

    def test_metrics_conflicts_and_invalid_counters_fail(self):
        first = dict(provider='codex', native='one', response_id='r1', input=10, cached_input=8, output=2)
        cases = [[first, dict(first, output=3)], [dict(first, input=True)],
                 [dict(first, cached_input=11)], [dict(first, reasoning=3)]]
        for rows in cases:
            (self.root / 'usage.jsonl').write_text('\n'.join(json.dumps(x) for x in rows))
            self.run_tool('metrics', '--ledger', 'usage.jsonl', '--output', 'bad-usage.json', expected=2)
            self.assertFalse((self.root / 'bad-usage.json').exists())

    def test_policy_reads_shared_three_round_default(self):
        value = json.loads(self.run_tool('policy').stdout)
        self.assertEqual(value['max_repair_rounds'], 3)
        self.assertIs(value['initial_review_counts_as_repair_round'], False)
        self.assertEqual(value['ask_after_same_failure_rounds_without_new_evidence_or_plan'], 2)


if __name__ == '__main__':
    unittest.main()
