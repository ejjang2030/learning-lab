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

    def test_obsolete_managed_output_detected(self):
        outputs = build.render(self.root)
        obsolete = self.root / 'dist/obsolete-release.zip'
        obsolete.parent.mkdir(parents=True, exist_ok=True)
        obsolete.write_bytes(b'old-release')
        self.assertIn('dist/obsolete-release.zip', build.stale_files(self.root, outputs))

    def test_korean_and_repeated_heading_anchors(self):
        (self.root / 'korean.md').write_text('# 학습 기록\n# 학습 기록\n', encoding='utf-8')
        (self.root / 'korean-links.md').write_text(
            '[first](korean.md#학습-기록)\n[second](korean.md#학습-기록-1)\n', encoding='utf-8')
        self.assertFalse(any('korean' in error for error in validate.link_errors(self.root)))

    def test_version_propagates_to_all_entrypoints(self):
        (self.root / 'VERSION').write_text('3.2.1\n', encoding='utf-8')
        outputs = build.render(self.root)
        self.assertIn(b'version: "3.2.1"', outputs[build.CORE])
        self.assertIn(b'version: "3.2.1"', outputs[build.SKILL])
        for name in ['platforms/chatgpt/PROJECT_INSTRUCTIONS.md', 'platforms/universal/SYSTEM_PROMPT.md']:
            self.assertIn(b'Learning Lab 3.2.1', outputs[name])

    def test_skill_archive_contains_every_local_reference(self):
        import re
        outputs = build.render(self.root)
        with zipfile.ZipFile(io.BytesIO(outputs['dist/learning-lab-skill.zip'])) as archive:
            skill = archive.read('learning-lab/SKILL.md').decode()
            targets = re.findall(r'\]\((references/[^)]+)\)', skill)
            self.assertTrue(targets)
            for target in targets:
                self.assertIn('learning-lab/' + target, archive.namelist())
            self.assertEqual((self.root / 'LICENSE').read_bytes(), archive.read('learning-lab/LICENSE'))

    def test_privacy_findings_do_not_echo_values(self):
        fake = 'test' + '@' + 'example.invalid'
        (self.root / 'private-example.md').write_text(fake, encoding='utf-8')
        errors = validate.privacy_errors(self.root)
        self.assertTrue(any('email address' in error for error in errors))
        self.assertTrue(all(fake not in error for error in errors))


if __name__ == '__main__':
    unittest.main()
