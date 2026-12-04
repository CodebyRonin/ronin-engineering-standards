"""Check that the RES validator accepts valid files and catches common errors.
Run these tests when maintaining the library or its validation script.
"""
import shutil
import tempfile
import unittest
from pathlib import Path

from validate import ROOT, validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'res'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '.venv', '__pycache__'))

    def change(self, path, before, after):
        file = self.root / path
        text = file.read_text(encoding='utf-8')
        self.assertIn(before, text)
        file.write_text(text.replace(before, after, 1), encoding='utf-8')

    def assert_error(self, fragment):
        errors, _ = validate(self.root)
        self.assertTrue(any(fragment in error for error in errors), errors)

    def test_valid(self):
        errors, counts = validate(self.root)
        self.assertEqual(errors, [])
        self.assertGreater(counts['MUST'], 0)

    def test_duplicate_id(self):
        self.change('standards/security.md', 'SEC-002', 'SEC-001')
        self.assert_error('Duplicate rule ID SEC-001')

    def test_wrong_index_count(self):
        self.change('standards/README.md', '`SEC` | 9', '`SEC` | 99')
        self.assert_error('index count')

    def test_missing_evidence(self):
        self.change('standards/security.md', '**Evidence:**', '**Proof:**')
        self.assert_error('missing evidence guidance')

    def test_malformed_heading(self):
        self.change('standards/security.md', 'SEC-001 — MUST', 'SEC-001 — REQUIRED')
        self.assert_error('malformed or missing rule heading')

    def test_broken_link(self):
        with (self.root / 'README.md').open('a', encoding='utf-8') as file:
            file.write('\n[Broken test link](missing.md)\n')
        self.assert_error('invalid local link missing.md')

    def test_invalid_version(self):
        self.change('VERSION', (self.root / 'VERSION').read_text(encoding='utf-8').strip(), 'draft')
        self.assert_error('Invalid VERSION')

    def test_missing_changelog_version(self):
        self.change('VERSION', (self.root / 'VERSION').read_text(encoding='utf-8').strip(), '999999.0.0')
        self.assert_error('CHANGELOG.md has no entry')

    def test_matching_future_version(self):
        current = (self.root / 'VERSION').read_text(encoding='utf-8').strip()
        self.change('VERSION', current, '999999.0.0')
        self.change('CHANGELOG.md', f'## {current}', '## 999999.0.0')
        errors, _ = validate(self.root)
        self.assertEqual(errors, [])

    def test_missing_required_file(self):
        (self.root / 'foundation/governance.md').unlink()
        self.assert_error('Missing required file: foundation/governance.md')

    def test_unindexed_module(self):
        (self.root / 'standards/extra.md').write_text('# Extra\n', encoding='utf-8')
        self.assert_error('Standards index mismatch: extra.md')


if __name__ == '__main__':
    unittest.main()
