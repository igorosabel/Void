#!/usr/bin/env python3
"""Exercise legal history and publication checks using temporary Git repositories."""
import json
import os
import runpy
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from preview_package import create_package, sha256, source_identity

HERE = Path(__file__).resolve().parent
VALIDATE = runpy.run_path(str(HERE / 'check-preview-publication.py'))['validate']


class PublicationTests(unittest.TestCase):
    def setUp(self) -> None:
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name).resolve()
        patcher = patch.dict(os.environ, {'GITHUB_SHA': ''})
        patcher.start()
        self.addCleanup(patcher.stop)
        (self.root / 'scripts').mkdir()
        shutil.copyfile(HERE / 'generate-legal-documents.py',
                        self.root / 'scripts/generate-legal-documents.py')
        self.git('init', '-q')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.com')
        self.git('config', 'core.autocrlf', 'false')
        (self.root / '.gitignore').write_text('/dist/\n', encoding='utf-8')
        self.write('package.json', {'version': '0.1.0'})
        self.write('package-lock.json', {})
        self.catalog = {'schemaVersion': 1, 'documents': {
            kind: {'currentVersion': None, 'versions': []}
            for kind in ('terms', 'privacy')
        }}
        self.api = runpy.run_path(str(self.root / 'scripts/generate-legal-documents.py'))
        self.save_catalog()
        self.generate()
        self.empty = self.commit()

    def git(self, *args: str) -> str:
        return subprocess.check_output(
            ['git', '-C', str(self.root), *args], text=True,
        ).strip()

    def commit(self) -> str:
        self.git('add', '.')
        self.git('commit', '-qm', 'Fixture revision')
        return self.git('rev-parse', 'HEAD')

    def write(self, relative: str, data: dict) -> bytes:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(data, ensure_ascii=False) + '\n').encode('utf-8')
        path.write_bytes(raw)
        return raw

    def save_catalog(self) -> None:
        self.write('docs/legal/catalog.json', self.catalog)

    def publish(self, kind: str, version: str = '1.0', language: str = 'es',
                title: str = 'Synthetic test content', date: str = '2020-01-01') -> None:
        data = self.write(f'docs/legal/{kind}/{version}/{language}.json', {
            'schemaVersion': 1, 'document': kind, 'version': version,
            'language': language, 'status': 'published', 'publishedAt': date,
            'effectiveAt': date, 'title': title,
            'sections': [{'heading': 'Fixture', 'blocks': [
                {'type': 'paragraph', 'text': 'Synthetic test data only.'},
            ]}],
        })
        doc = self.catalog['documents'][kind]
        entry = next((e for e in doc['versions'] if e['version'] == version), None)
        if entry is None:
            entry = {'version': version, 'languages': {}}
            doc['versions'].append(entry)
        entry['languages'][language] = sha256(data)
        doc['currentVersion'] = version
        self.save_catalog()

    def generate(self) -> None:
        self.api['run'](self.root, check=False, require_published=False)

    def regenerate(self) -> None:
        # Simulate changing both the source and derived history in one commit.
        shutil.rmtree(self.root / 'public/legal')
        self.generate()

    def published_base(self) -> str:
        self.publish('terms')
        self.publish('privacy')
        self.generate()
        return self.commit()

    def candidate(self, override: dict[str, bytes] | None = None) -> Path:
        files = {'index.html': b'fixture'}
        for path in (self.root / 'public/legal').rglob('*.json'):
            files[path.relative_to(self.root / 'public').as_posix()] = path.read_bytes()
        files.update(override or {})
        directory = self.root / 'dist/candidate'
        create_package(directory, files, source_identity(self.root, require_clean=True))
        return directory

    def test_empty_history_allowed_in_normal_ci(self) -> None:
        VALIDATE(self.root, self.empty)

    def test_missing_documents_block_publication(self) -> None:
        with self.assertRaisesRegex(ValueError, 'no current published edition'):
            VALIDATE(self.root, None, True, True, self.root / 'dist/candidate')

    def test_new_release_preserves_history(self) -> None:
        base = self.published_base()
        self.publish('terms', '2.0')
        self.publish('privacy', language='en')
        self.generate()
        self.commit()
        VALIDATE(self.root, base)

    def test_rewritten_history_detected_even_with_valid_current_manifest(self) -> None:
        base = self.published_base()
        self.publish('terms', title='Altered previously published text')
        self.regenerate()
        self.commit()
        with self.assertRaisesRegex(ValueError, 'Published history changed or removed'):
            VALIDATE(self.root, base)

    def test_deleted_edition_rejected(self) -> None:
        base = self.published_base()
        self.catalog['documents']['privacy'] = {'currentVersion': None, 'versions': []}
        self.save_catalog()
        self.regenerate()
        self.commit()
        with self.assertRaisesRegex(ValueError, 'Published history changed or removed'):
            VALIDATE(self.root, base)

    def test_invalid_baseline_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'full lowercase commit SHA'):
            VALIDATE(self.root, 'HEAD')

    def test_nonancestor_rejected(self) -> None:
        self.git('checkout', '-qb', 'other')
        self.write('other.json', {'other': True})
        other = self.commit()
        self.git('checkout', '-q', '--detach', self.empty)
        with self.assertRaises(subprocess.CalledProcessError):
            VALIDATE(self.root, other)

    def test_publication_requires_explicit_baseline_mode(self) -> None:
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            VALIDATE(self.root, None, True, False, self.root / 'dist/candidate')
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            VALIDATE(self.root, self.empty, True, True, self.root / 'dist/candidate')

    def test_first_release_technical_prerequisites(self) -> None:
        self.published_base()
        VALIDATE(self.root, None, True, True, self.candidate())

    def test_subsequent_release_technical_prerequisites(self) -> None:
        base = self.published_base()
        self.publish('terms', '2.0')
        self.generate()
        self.commit()
        VALIDATE(self.root, base, True, False, self.candidate())

    def test_future_legal_date_rejected(self) -> None:
        self.publish('terms', date='2999-01-01')
        self.publish('privacy')
        self.generate()
        self.commit()
        with self.assertRaisesRegex(ValueError, 'future'):
            VALIDATE(self.root, None, True, True, self.root / 'dist/candidate')

    def test_candidate_legal_bytes_mismatch(self) -> None:
        self.published_base()
        candidate = self.candidate({'legal/terms/1.0/es.json': b'changed'})
        with self.assertRaisesRegex(ValueError, 'Candidate legal bytes differ'):
            VALIDATE(self.root, None, True, True, candidate)

    def test_candidate_extra_legal_file_rejected(self) -> None:
        self.published_base()
        candidate = self.candidate({'legal/extra.json': b'not authorized'})
        with self.assertRaisesRegex(ValueError, 'Candidate legal inventory differs'):
            VALIDATE(self.root, None, True, True, candidate)

    def test_dirty_source_rejected_for_publication(self) -> None:
        self.published_base()
        candidate = self.candidate()
        self.write('untracked.json', {'dirty': True})
        with self.assertRaisesRegex(ValueError, 'uncommitted changes'):
            VALIDATE(self.root, None, True, True, candidate)


if __name__ == '__main__':
    unittest.main(verbosity=2)
