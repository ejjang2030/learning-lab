"""Regression tests for packaging invariants, using isolated temporary copies."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile
import io

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import build
import validate

ROOT = Path(__file__).resolve().parents[1]


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for name in ['VERSION', 'LICENSE', build.CORE, build.SKILL,
                     build.REFS + 'study-time-model.md',
                     'platforms/chatgpt/PROJECT_INSTRUCTIONS.md', 'platforms/universal/SYSTEM_PROMPT.md']:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, path)

    def tearDown(self):
        self.temp.cleanup()

    def test_repeat_build_is_byte_identical_including_zips(self):
        first = build.render(self.root)
        for name, data in first.items():
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        self.assertEqual(first, build.render(self.root))
        self.assertEqual([], build.stale_files(self.root, first))

    def test_zip_contains_exact_sources_and_no_local_paths(self):
        outputs = build.render(self.root)
        with zipfile.ZipFile(io.BytesIO(outputs['dist/learning-lab-chatgpt.zip'])) as archive:
            self.assertEqual(outputs['dist/chatgpt/learning-lab-core.md'], archive.read('learning-lab-core.md'))
            self.assertEqual((self.root / 'LICENSE').read_bytes(), archive.read('LICENSE'))
            for info in archive.infolist():
                self.assertFalse(info.filename.startswith('/'))
                self.assertNotIn('..', Path(info.filename).parts)
                self.assertEqual((1980, 1, 1, 0, 0, 0), info.date_time)

    def test_stale_output_detected(self):
        outputs = build.render(self.root)
        path = self.root / 'dist/chatgpt/learning-lab-core.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('corrupted', encoding='utf-8')
        self.assertIn(path.relative_to(self.root).as_posix(), build.stale_files(self.root, outputs))

    def test_all_sections_are_extracted_verbatim(self):
        outputs = build.render(self.root)
        sections = build.sections_of(outputs[build.CORE].decode())
        for name, selection in build.MODULES.items():
            content = outputs[build.REFS + name + '.md'].decode()
            self.assertTrue(content.endswith(''.join(sections[str(s)] for s in selection)))

    def test_missing_section_rejected(self):
        core = (self.root / build.CORE).read_text(encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'section coverage'):
            build.sections_of(core.replace('## 44. ', '## removed. ', 1))

    def test_broken_relative_link_and_fragment_detected(self):
        (self.root / 'target.md').write_text('# Valid heading\n', encoding='utf-8')
        source = self.root / 'links.md'
        source.write_text('[ok](target.md#valid-heading)\n[bad](missing.md)\n[bad anchor](target.md#nope)\n', encoding='utf-8')
        errors = validate.link_errors(self.root)
        self.assertTrue(any('missing link: missing.md' in error for error in errors))
        self.assertTrue(any('missing anchor: target.md#nope' in error for error in errors))
        self.assertFalse(any('valid-heading' in error for error in errors))

    def test_frontmatter_validation(self):
        text = (self.root / build.SKILL).read_text(encoding='utf-8')
        self.assertEqual('learning-lab', validate.frontmatter(text)['name'])
        with self.assertRaisesRegex(ValueError, 'Unsupported skill metadata'):
            validate.frontmatter(text.replace('name: learning-lab', 'unsupported: value\nname: learning-lab'))
        with self.assertRaisesRegex(ValueError, 'Invalid skill name'):
            validate.frontmatter(text.replace('name: learning-lab', 'name: Learning--Lab'))

    def test_manifest_hashes_match_outputs(self):
        outputs = build.render(self.root)
        manifest = json.loads(outputs['dist/manifest.json'])
        for name, expected in manifest['files'].items():
            self.assertEqual(expected, build.sha(outputs[name]))

    def test_privacy_findings_do_not_echo_values(self):
        fake = 'test' + '@' + 'example.invalid'
        (self.root / 'private-example.md').write_text(fake, encoding='utf-8')
        errors = validate.privacy_errors(self.root)
        self.assertTrue(any('email address' in error for error in errors))
        self.assertTrue(all(fake not in error for error in errors))


if __name__ == '__main__':
    unittest.main()
