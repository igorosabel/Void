#!/usr/bin/env python3
"""Exercise the legal generator against isolated synthetic repositories."""

import hashlib
import json
import contextlib
import io
import runpy
import tempfile
import unittest
from pathlib import Path

GENERATOR = runpy.run_path(str(Path(__file__).with_name('generate-legal-documents.py')))['run']


class LegalDocumentsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.catalog = {'schemaVersion': 1, 'documents': {
            kind: {'currentVersion': None, 'versions': []}
            for kind in ('terms', 'privacy')
        }}
        self.save_catalog()

    def write_json(self, relative: str, data: dict) -> bytes:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(data, ensure_ascii=False, indent=4) + '\n').encode('utf-8')
        path.write_bytes(raw)
        return raw

    def save_catalog(self) -> None:
        self.write_json('docs/legal/catalog.json', self.catalog)

    def invoke(self, *args: str, success: bool = True) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            if success:
                GENERATOR(self.root.resolve(), '--check' in args, '--require-published' in args)
            else:
                with self.assertRaises((OSError, ValueError, UnicodeError)):
                    GENERATOR(self.root.resolve(), '--check' in args, '--require-published' in args)

    def edition(self, kind: str = 'terms', version: str = '1.0', language: str = 'es',
                status: str = 'published', selected: bool = True, **changes: object) -> bytes:
        document = {'schemaVersion': 1, 'document': kind, 'version': version,
                    'language': language, 'status': status, 'publishedAt': '2020-01-01',
                    'effectiveAt': '2020-01-01', 'title': 'Fixture sintética — no publicable',
                    'sections': [{'heading': 'Ejemplo', 'blocks': [
                        {'type': 'paragraph', 'text': 'Contenido de prueba: áéíóú.'},
                        {'type': 'list', 'items': ['Uno', 'Dos']}
                    ]}]}
        document.update(changes)
        data = self.write_json(f'docs/legal/{kind}/{version}/{language}.json', document)
        if selected:
            record = self.catalog['documents'][kind]
            entry = next((e for e in record['versions'] if e['version'] == version), None)
            if entry is None:
                entry = {'version': version, 'languages': {}}
                record['versions'].append(entry)
            entry['languages'][language] = hashlib.sha256(data).hexdigest()
            record['currentVersion'] = version
            self.save_catalog()
        return data

    def manifest(self) -> dict:
        return json.loads((self.root / 'public/legal/manifest.json').read_bytes())

    def test_empty_catalog_and_idempotency(self) -> None:
        self.invoke()
        path = self.root / 'public/legal/manifest.json'
        original = path.read_bytes()
        self.invoke('--check')
        self.invoke()
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(self.manifest()['documents'], self.catalog['documents'])

    def test_unselected_draft_is_never_exported(self) -> None:
        self.edition(status='draft', selected=False, publishedAt=None, effectiveAt=None, sections=[])
        self.invoke()
        self.assertEqual(list((self.root / 'public/legal').rglob('*.json')),
                         [self.root / 'public/legal/manifest.json'])

    def test_exact_bytes_and_reference(self) -> None:
        data = self.edition()
        self.invoke()
        ref = self.manifest()['documents']['terms']['versions'][0]['languages']['es']
        self.assertEqual(ref['sha256'], hashlib.sha256(data).hexdigest())
        self.assertEqual(ref['bytes'], len(data))
        self.assertEqual(ref['url'], '/legal/terms/1.0/es.json')
        self.assertEqual((self.root / 'public/legal/terms/1.0/es.json').read_bytes(), data)
        self.invoke('--check')

    def test_hash_mismatch_fails_before_writing(self) -> None:
        self.edition()
        self.catalog['documents']['terms']['versions'][0]['languages']['es'] = '0' * 64
        self.save_catalog()
        self.invoke(success=False)
        self.assertFalse((self.root / 'public/legal').exists())

    def test_selected_draft_rejected(self) -> None:
        self.edition(status='draft')
        self.invoke(success=False)
        self.assertFalse((self.root / 'public/legal').exists())

    def test_current_pointer_must_reference_an_edition(self) -> None:
        self.catalog['documents']['terms']['currentVersion'] = '1.0'
        self.save_catalog()
        self.invoke(success=False)

    def test_bad_dates_and_unsupported_blocks(self) -> None:
        self.edition(effectiveAt='2019-12-31')
        self.invoke(success=False)
        self.edition(sections=[{'heading': 'Example', 'blocks': [{'type': 'html', 'text': '<b>test</b>'}]}])
        self.invoke(success=False)

    def test_modified_published_source_even_with_new_hash_rejected(self) -> None:
        original = self.edition()
        self.invoke()
        self.edition(title='Changed text')
        self.invoke(success=False)
        self.assertEqual((self.root / 'public/legal/terms/1.0/es.json').read_bytes(), original)

    def test_public_tampering_is_not_overwritten(self) -> None:
        self.edition()
        self.invoke()
        path = self.root / 'public/legal/terms/1.0/es.json'
        path.write_bytes(b'changed\n')
        self.invoke(success=False)
        self.invoke('--check', success=False)
        self.assertEqual(path.read_bytes(), b'changed\n')

    def test_new_version_retains_previous_and_uses_explicit_pointer(self) -> None:
        original = self.edition(version='2.0')
        self.invoke()
        self.edition(version='10.0')
        self.invoke()
        self.catalog['documents']['terms']['currentVersion'] = '2.0'
        self.save_catalog()
        self.invoke()
        self.assertEqual(self.manifest()['documents']['terms']['currentVersion'], '2.0')
        self.assertEqual((self.root / 'public/legal/terms/2.0/es.json').read_bytes(), original)
        self.assertEqual(len(self.manifest()['documents']['terms']['versions']), 2)

    def test_removal_of_history_rejected_even_if_output_deleted(self) -> None:
        self.edition()
        self.invoke()
        (self.root / 'public/legal/terms/1.0/es.json').unlink()
        self.catalog['documents']['terms'] = {'currentVersion': None, 'versions': []}
        self.save_catalog()
        self.invoke(success=False)

    def test_adding_translation_preserves_original(self) -> None:
        original = self.edition()
        self.invoke()
        self.edition(language='eu')
        self.invoke()
        self.assertEqual((self.root / 'public/legal/terms/1.0/es.json').read_bytes(), original)
        self.assertEqual(set(self.manifest()['documents']['terms']['versions'][0]['languages']), {'es', 'eu'})

    def test_unsafe_identifiers_rejected(self) -> None:
        self.catalog['documents']['terms']['versions'] = [{'version': '../x', 'languages': {'es': '0' * 64}}]
        self.save_catalog()
        self.invoke(success=False)
        self.catalog['documents']['terms']['versions'] = []
        self.edition()
        self.catalog['documents']['terms']['versions'][0]['languages']['nul'] = '0' * 64
        self.save_catalog()
        self.invoke(success=False)

    def test_duplicate_keys_and_crlf_rejected(self) -> None:
        path = self.root / 'docs/legal/catalog.json'
        path.write_bytes(b'{"schemaVersion":1,"schemaVersion":1}\n')
        self.invoke(success=False)
        self.save_catalog()
        path.write_bytes(path.read_bytes().replace(b'\n', b'\r\n'))
        self.invoke(success=False)

    def test_check_does_not_create_outputs(self) -> None:
        self.invoke('--check', success=False)
        self.assertFalse((self.root / 'public/legal').exists())
        self.invoke()
        self.edition()
        self.invoke('--check', success=False)
        self.assertFalse((self.root / 'public/legal/terms/1.0/es.json').exists())

    def test_unexpected_public_file_rejected(self) -> None:
        self.invoke()
        self.write_json('public/legal/unexpected.json', {})
        self.invoke('--check', success=False)
        self.invoke(success=False)

    def test_publication_gate_requires_both_effective_editions(self) -> None:
        self.invoke()
        self.invoke('--check', '--require-published', success=False)
        self.edition()
        self.edition(kind='privacy')
        self.invoke()
        self.invoke('--check', '--require-published')

    def test_publication_gate_rejects_future_effective_date(self) -> None:
        self.edition(effectiveAt='9999-12-31')
        self.edition(kind='privacy')
        self.invoke()
        self.invoke('--check', '--require-published', success=False)


if __name__ == '__main__':
    unittest.main(verbosity=2)
