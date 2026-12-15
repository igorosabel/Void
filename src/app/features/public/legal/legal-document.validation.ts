import {
  LegalBlock,
  LegalCatalog,
  LegalDocument,
  LegalDocumentKind,
  LegalManifest,
  LegalReference,
  LegalSection,
  LegalVersion,
} from '@app/features/public/legal/legal-document.models';

function invalid(): never {
  throw new Error('Invalid legal document data');
}

function record(value: unknown): Record<string, unknown> {
  if (typeof value !== 'object' || value === null || Array.isArray(value)) {
    return invalid();
  }
  return value as Record<string, unknown>;
}

function fields(value: unknown, keys: readonly string[]): Record<string, unknown> {
  const object: Record<string, unknown> = record(value);
  if (Object.keys(object).length !== keys.length || !keys.every((key: string): boolean => Object.hasOwn(object, key))) {
    return invalid();
  }
  return object;
}

function array(value: unknown, nonempty: boolean = false): unknown[] {
  if (!Array.isArray(value) || (nonempty && value.length === 0)) {
    return invalid();
  }
  return value as unknown[];
}

function text(value: unknown): string {
  if (typeof value !== 'string' || value.trim().length === 0) {
    return invalid();
  }
  // Reject unpaired UTF-16 surrogates, including escaped JSON surrogates.
  for (let index: number = 0; index < value.length; index += 1) {
    const code: number = value.charCodeAt(index);
    if (code >= 0xd800 && code <= 0xdbff) {
      const next: number = value.charCodeAt(index + 1);
      if (!(next >= 0xdc00 && next <= 0xdfff)) {
        return invalid();
      }
      index += 1;
    } else if (code >= 0xdc00 && code <= 0xdfff) {
      return invalid();
    }
  }
  return value;
}

export function isLegalVersion(value: unknown): value is string {
  return typeof value === 'string' && /^[0-9][0-9a-z._-]{0,31}$/.test(value) &&
    !value.endsWith('.') && !value.includes('..') && !/\s/.test(value);
}

function version(value: unknown): string {
  return isLegalVersion(value) ? value : invalid();
}

function language(value: string): string {
  if (value.length > 16 || !/^[a-z]{2,3}(?:-[a-z0-9]{2,8})*$/.test(value) ||
    /\s/.test(value) || ['con', 'prn', 'aux', 'nul'].includes(value)) {
    return invalid();
  }
  return value;
}

function date(value: unknown): string {
  if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value) || value.length !== 10 || value.startsWith('0000-')) {
    return invalid();
  }
  const parsed: Date = new Date(`${value}T00:00:00.000Z`);
  if (!Number.isFinite(parsed.getTime()) || parsed.toISOString().slice(0, 10) !== value) {
    return invalid();
  }
  return value;
}

function reference(value: unknown, expectedUrl: string): LegalReference {
  const object: Record<string, unknown> = fields(value, ['url', 'sha256', 'bytes', 'publishedAt', 'effectiveAt']);
  const sha256: unknown = object['sha256'];
  const bytes: unknown = object['bytes'];
  const publishedAt: string = date(object['publishedAt']);
  const effectiveAt: string = date(object['effectiveAt']);
  if (object['url'] !== expectedUrl || typeof sha256 !== 'string' || sha256.length !== 64 ||
    !/^[0-9a-f]{64}$/.test(sha256) || typeof bytes !== 'number' || !Number.isSafeInteger(bytes) ||
    bytes <= 0 || effectiveAt < publishedAt) {
    return invalid();
  }
  return { url: expectedUrl, sha256, bytes, publishedAt, effectiveAt };
}

function catalog(value: unknown, kind: LegalDocumentKind): LegalCatalog {
  const object: Record<string, unknown> = fields(value, ['currentVersion', 'versions']);
  const currentVersion: string | null = object['currentVersion'] === null ? null : version(object['currentVersion']);
  const seen: Set<string> = new Set<string>();
  const versions: LegalVersion[] = array(object['versions']).map((entry: unknown): LegalVersion => {
    const item: Record<string, unknown> = fields(entry, ['version', 'languages']);
    const id: string = version(item['version']);
    if (seen.has(id)) {
      return invalid();
    }
    seen.add(id);
    const languages: Record<string, unknown> = record(item['languages']);
    if (!Object.hasOwn(languages, 'es')) {
      return invalid();
    }
    const references: Record<string, LegalReference> = {};
    for (const key of Object.keys(languages)) {
      const code: string = language(key);
      references[code] = reference(languages[code], `/legal/${kind}/${id}/${code}.json`);
    }
    return { version: id, languages: references };
  });
  if (currentVersion !== null && !seen.has(currentVersion)) {
    return invalid();
  }
  return { currentVersion, versions };
}

export function decodeLegalJson(bytes: ArrayBuffer): unknown {
  const raw: Uint8Array = new Uint8Array(bytes);
  if ((raw[0] === 0xef && raw[1] === 0xbb && raw[2] === 0xbf) || raw.includes(13)) {
    return invalid();
  }
  const decoded: string = new TextDecoder('utf-8', { fatal: true }).decode(raw);
  return JSON.parse(decoded) as unknown;
}

export function parseLegalManifest(value: unknown): LegalManifest {
  const object: Record<string, unknown> = fields(value, ['schemaVersion', 'documents']);
  if (object['schemaVersion'] !== 1) {
    return invalid();
  }
  const documents: Record<string, unknown> = fields(object['documents'], ['terms', 'privacy']);
  return {
    schemaVersion: 1,
    documents: {
      terms: catalog(documents['terms'], 'terms'),
      privacy: catalog(documents['privacy'], 'privacy'),
    },
  };
}

function block(value: unknown): LegalBlock {
  const object: Record<string, unknown> = record(value);
  if (object['type'] === 'paragraph') {
    fields(object, ['type', 'text']);
    return { type: 'paragraph', text: text(object['text']) };
  }
  if (object['type'] === 'list') {
    fields(object, ['type', 'items']);
    return { type: 'list', items: array(object['items'], true).map(text) };
  }
  return invalid();
}

function section(value: unknown): LegalSection {
  const object: Record<string, unknown> = fields(value, ['heading', 'blocks']);
  return { heading: text(object['heading']), blocks: array(object['blocks'], true).map(block) };
}

export function parseLegalDocument(value: unknown, kind: LegalDocumentKind, id: string, code: string, ref: LegalReference): LegalDocument {
  const object: Record<string, unknown> = fields(value, ['schemaVersion', 'document', 'version', 'language', 'status', 'publishedAt', 'effectiveAt', 'title', 'sections']);
  if (object['schemaVersion'] !== 1 || object['document'] !== kind || object['version'] !== id ||
    object['language'] !== code || object['status'] !== 'published' || object['publishedAt'] !== ref.publishedAt ||
    object['effectiveAt'] !== ref.effectiveAt) {
    return invalid();
  }
  return {
    schemaVersion: 1,
    document: kind,
    version: id,
    language: code,
    status: 'published',
    publishedAt: ref.publishedAt,
    effectiveAt: ref.effectiveAt,
    title: text(object['title']),
    sections: array(object['sections'], true).map(section),
  };
}

export async function verifyLegalBytes(bytes: ArrayBuffer, ref: LegalReference): Promise<void> {
  if (bytes.byteLength !== ref.bytes || !globalThis.crypto?.subtle) {
    return invalid();
  }
  const digest: ArrayBuffer = await globalThis.crypto.subtle.digest('SHA-256', bytes);
  const hex: string = Array.from(new Uint8Array(digest), (byte: number): string => byte.toString(16).padStart(2, '0')).join('');
  if (hex !== ref.sha256) {
    return invalid();
  }
}
