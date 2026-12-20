#!/usr/bin/env python3
"""Exercise real/synthetic journal transitions, recovery and retention in disposable layouts."""
from __future__ import annotations

import json
import os
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

if os.name == 'posix':
    import preview_activate as a
    import preview_recover as r
    from preview_retention import execute
    from preview_real_release import real_id
    from preview_bundles import pool_path


@unittest.skipUnless(os.name == 'posix', 'Mixed activation requires Linux')
class MixedTests(unittest.TestCase):
    def setUp(self):
        # Reuse the already-tested disposable promotion fixture without inheriting its tests.
        fixture_class = runpy.run_path(str(Path(__file__).with_name('test-preview-real-release.py')))['RealReleaseTests']
        self.fixture = fixture_class('test_check_only')
        self.addCleanup(self.fixture.doCleanups)
        self.fixture.setUp()
        self.fixture.promote('promote')
        self.layout = self.fixture.layout
        self.selection = self.fixture.selection
        self.real = self.fixture.target
        self.previous = json.loads(self.layout.current.read_bytes())
        self.before = os.readlink(self.layout.public)
        self.pool = pool_path(self.layout)

    def plan(self, synthetic=False):
        return a.plan(self.layout, self.selection.manifest_sha, self.selection.archive_sha, synthetic=synthetic)

    def activate(self):
        return a.activate(self.layout, self.selection.manifest_sha, self.selection.archive_sha, synthetic=False)

    def confirm_real(self):
        t = self.activate()
        r.confirm(self.layout, t['operationId'], expected_synthetic=False)
        return t

    def switch_synthetic(self):
        return a.activate(self.layout, self.previous['manifestSha256'], self.previous['archiveSha256'])

    def test_real_plan_read_only(self):
        before_pool = self.fixture.pool_snapshot()
        t = self.plan()
        self.assertEqual(t['previous'], self.previous)
        self.assertFalse(t['target']['synthetic'])
        self.assertTrue(t['target']['sourceProvenanceVerified'])
        self.assertEqual(t['missingRequiredFiles'], [])
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(os.readlink(self.layout.public), self.before)
        self.assertEqual(self.fixture.pool_snapshot(), before_pool)

    def test_explicit_real_type(self):
        with self.assertRaises((ValueError, OSError)):
            self.plan(synthetic=True)

    def test_provisional_and_confirm(self):
        t = self.activate()
        self.assertEqual(t['phase'], 'switched')
        self.assertEqual(os.readlink(self.layout.public), str(self.real/'browser'))
        self.assertEqual(json.loads(self.layout.current.read_bytes()), self.previous)
        self.assertEqual((self.pool/'main-REAL1234.js').read_bytes(), b'real bundle')
        self.assertEqual(r.status(self.layout)['public'], 'target')
        finished = r.confirm(self.layout, t['operationId'], expected_synthetic=False)
        self.assertEqual(finished['phase'], 'confirmed')
        value = r.status(self.layout)
        self.assertEqual(value['current']['releaseId'], self.real.name)
        self.assertIsNone(value['pending'])
        self.assertFalse(value['current']['publicationAuthorized'])

    def test_revert_to_synthetic(self):
        t = self.activate()
        r.revert(self.layout, t['operationId'], expected_synthetic=False)
        self.assertEqual(os.readlink(self.layout.public), self.before)
        self.assertEqual(r.status(self.layout)['current'], self.previous)
        self.assertEqual((self.pool/'main-REAL1234.js').read_bytes(), b'real bundle')

    def test_real_to_synthetic_and_confirm(self):
        self.confirm_real()
        t = self.switch_synthetic()
        r.confirm(self.layout, t['operationId'], expected_synthetic=True)
        self.assertEqual(r.status(self.layout)['current']['releaseId'], self.previous['releaseId'])

    def test_real_to_synthetic_then_revert(self):
        self.confirm_real()
        t = self.switch_synthetic()
        r.revert(self.layout, t['operationId'], expected_synthetic=True)
        self.assertEqual(r.status(self.layout)['current']['releaseId'], self.real.name)
        self.assertEqual(os.readlink(self.layout.public), str(self.real/'browser'))

    def test_real_to_real(self):
        self.confirm_real()
        selection = self.fixture.make_real({'main-NEXT1234.js': b'next'})
        self.fixture.promote('promote', selection=selection)
        t = a.activate(self.layout, selection.manifest_sha, selection.archive_sha, synthetic=False)
        self.assertEqual(t['previous']['releaseId'], self.real.name)
        r.confirm(self.layout, t['operationId'], expected_synthetic=False)
        self.assertEqual(r.status(self.layout)['current']['releaseId'], real_id(selection.manifest_sha))

    def test_wrong_operation_type(self):
        t = self.activate()
        for action in (r.confirm, r.revert):
            with self.assertRaisesRegex(ValueError, 'type differs'):
                action(self.layout, t['operationId'], expected_synthetic=True)
        self.assertEqual(r.status(self.layout)['pending']['phase'], 'switched')
        r.revert(self.layout, t['operationId'], expected_synthetic=False)

    def test_tampered_target_refuses_confirm_but_reverts(self):
        t = self.activate()
        (self.real/'browser/index.html').write_bytes(b'changed')
        with self.assertRaises(ValueError):
            r.confirm(self.layout, t['operationId'])
        r.revert(self.layout, t['operationId'])
        self.assertEqual(os.readlink(self.layout.public), self.before)

    def test_missing_target_can_revert(self):
        t = self.activate()
        self.real.rename(self.layout.releases/'missing-target')
        r.revert(self.layout, t['operationId'])
        self.assertEqual(os.readlink(self.layout.public), self.before)

    def test_missing_real_bundle_blocks_confirmation(self):
        t = self.activate()
        (self.pool/'main-REAL1234.js').unlink()
        with self.assertRaisesRegex(ValueError, 'Retained bundles missing'):
            r.confirm(self.layout, t['operationId'])
        r.revert(self.layout, t['operationId'])

    def test_retention_confirmed_real(self):
        self.confirm_real()
        value, _, _ = execute(self.layout)
        self.assertEqual(value['current']['releaseId'], self.real.name)
        item = next(x for x in value['releases'] if x['releaseId']==self.real.name)
        self.assertFalse(item['eligible'])
        self.assertIn('real-release-protected', item['reasons'])
        bundle = next(x for x in value['bundles'] if x['name']=='main-REAL1234.js')
        self.assertFalse(bundle['eligible'])

    def test_retention_reverted_real(self):
        t = self.activate()
        r.revert(self.layout, t['operationId'])
        value, _, _ = execute(self.layout)
        item = next(x for x in value['releases'] if x['releaseId']==self.real.name)
        self.assertFalse(item['eligible'])
        self.assertIn('rejected-operation', item['reasons'])

    def test_missing_historical_real_blocks_retention(self):
        t = self.activate()
        r.revert(self.layout, t['operationId'])
        self.real.rename(self.fixture.private/'lost-real')
        with self.assertRaisesRegex(ValueError, 'historical real release is missing'):
            execute(self.layout)

    def test_tampered_proof_blocks_activation(self):
        proof = self.fixture.evidence/(self.selection.manifest_sha+'.json')
        proof.write_bytes(proof.read_bytes()+b'\n')
        with self.assertRaises(ValueError):
            self.activate()
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(os.readlink(self.layout.public), self.before)

    def test_pool_collision_blocks_preflight_and_activation(self):
        path = self.pool/'main-REAL1234.js'
        path.write_bytes(b'wrong')
        path.chmod(0o640)
        for action in (self.plan, self.activate):
            with self.assertRaisesRegex(ValueError, 'collision'):
                action()
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(os.readlink(self.layout.public), self.before)

    def test_interrupted_switch_recovers_from_intent(self):
        original = a.os.replace
        def fail(src, dst):
            if dst == self.layout.public:
                raise OSError('switch interrupted')
            return original(src, dst)
        with patch.object(a.os, 'replace', side_effect=fail):
            with self.assertRaisesRegex(OSError, 'switch interrupted'):
                self.activate()
        state = r.status(self.layout)
        self.assertEqual(state['pending']['phase'], 'intent')
        self.assertEqual(state['public'], 'previous')
        r.revert(self.layout, state['pending']['operationId'])
        self.assertEqual(os.readlink(self.layout.public), self.before)

    def test_interrupted_confirmation_resumes(self):
        t = self.activate()
        original = r.atomic_record
        def fail(layout, path, value):
            if path == self.layout.current:
                raise OSError('confirm interrupted')
            return original(layout, path, value)
        with patch.object(r, 'atomic_record', side_effect=fail):
            with self.assertRaisesRegex(OSError, 'confirm interrupted'):
                r.confirm(self.layout, t['operationId'])
        self.assertEqual(r.status(self.layout)['pending']['phase'], 'confirming')
        with self.assertRaisesRegex(ValueError, 'confirmation decision'):
            r.revert(self.layout, t['operationId'])
        r.confirm(self.layout, t['operationId'])
        self.assertEqual(r.status(self.layout)['current']['releaseId'], self.real.name)

    def test_invalid_real_journal_schema_rejected(self):
        t = self.activate()
        data = json.loads(self.layout.transaction.read_bytes())
        del data['target']['provenanceReceiptSha256']
        self.layout.transaction.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'transaction target'):
            r.status(self.layout)

    def test_history_contiguous_across_types(self):
        self.confirm_real()
        t = self.switch_synthetic()
        r.confirm(self.layout, t['operationId'])
        value, _, _ = execute(self.layout)
        self.assertEqual(value['current']['operationId'], 3)
        self.assertEqual(len(list((self.layout.state/'operations').iterdir())), 3)


if __name__ == '__main__':
    unittest.main(verbosity=2)
