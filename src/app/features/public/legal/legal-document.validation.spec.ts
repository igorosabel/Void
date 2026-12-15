import { LegalManifest, LegalReference } from '@app/features/public/legal/legal-document.models';
import { decodeLegalJson, isLegalVersion, parseLegalDocument, parseLegalManifest } from '@app/features/public/legal/legal-document.validation';
import { describe, expect, it } from 'vitest';

const reference: LegalReference = {
  url: '/legal/terms/1.0/es.json',
  sha256: '0'.repeat(64),
  bytes: 42,
  publishedAt: '2020-01-01',
  effectiveAt: '2020-01-02',
};

function manifest(): unknown {
  return { schemaVersion: 1, documents: {
    terms: { currentVersion: '1.0', versions: [{ version: '1.0', languages: { es: reference } }] },
    privacy: { currentVersion: null, versions: [] },
  } };
}

function document(changes: Record<string, unknown> = {}): unknown {
  return { schemaVersion: 1, document: 'terms', version: '1.0', language: 'es', status: 'published',
    publishedAt: reference.publishedAt, effectiveAt: reference.effectiveAt, title: 'Test',
    sections: [{ heading: 'Test section', blocks: [{ type: 'paragraph', text: 'Test text' }] }], ...changes };
}

describe('Legal document validation', (): void => {
  it('should accept a consistent manifest', (): void => {
    const result: LegalManifest = parseLegalManifest(manifest());
    expect(result.documents.terms.currentVersion).toBe('1.0');
    expect(result.documents.privacy.currentVersion).toBeNull();
  });

  it('should reject unsafe identifiers', (): void => {
    expect(isLegalVersion('1.0')).toBe(true);
    expect(isLegalVersion('1..0')).toBe(false);
    expect(isLegalVersion('../1.0')).toBe(false);
    expect(isLegalVersion('1.0\n')).toBe(false);
  });

  it('should reject a dangling current version', (): void => {
    expect((): LegalManifest => parseLegalManifest({ schemaVersion: 1, documents: {
      terms: { currentVersion: '1.0', versions: [] }, privacy: { currentVersion: null, versions: [] },
    } })).toThrow();
  });

  it('should preserve literal document text', (): void => {
    const content: unknown = document({ title: '<b>Text</b>' });
    expect(parseLegalDocument(content, 'terms', '1.0', 'es', reference).title).toBe('<b>Text</b>');
  });

  it('should reject draft or mismatched identities', (): void => {
    expect((): unknown => parseLegalDocument(document({ status: 'draft' }), 'terms', '1.0', 'es', reference)).toThrow();
    expect((): unknown => parseLegalDocument(document({ document: 'privacy' }), 'terms', '1.0', 'es', reference)).toThrow();
  });

  it('should reject empty sections or mismatched dates', (): void => {
    expect((): unknown => parseLegalDocument(document({ sections: [] }), 'terms', '1.0', 'es', reference)).toThrow();
    expect((): unknown => parseLegalDocument(document({ effectiveAt: '2020-01-03' }), 'terms', '1.0', 'es', reference)).toThrow();
  });

  it('should reject BOM, CRLF and invalid UTF-8', (): void => {
    expect((): unknown => decodeLegalJson(new Uint8Array([0xef, 0xbb, 0xbf, 123, 125]).buffer)).toThrow();
    expect((): unknown => decodeLegalJson(new Uint8Array([123, 125, 13, 10]).buffer)).toThrow();
    expect((): unknown => decodeLegalJson(new Uint8Array([0xff]).buffer)).toThrow();
  });
});
