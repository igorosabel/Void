export type LegalDocumentKind = 'terms' | 'privacy';

export interface LegalParagraph {
  readonly type: 'paragraph';
  readonly text: string;
}

export interface LegalList {
  readonly type: 'list';
  readonly items: readonly string[];
}

export type LegalBlock = LegalParagraph | LegalList;

export interface LegalSection {
  readonly heading: string;
  readonly blocks: readonly LegalBlock[];
}

export interface LegalDocument {
  readonly schemaVersion: 1;
  readonly document: LegalDocumentKind;
  readonly version: string;
  readonly language: string;
  readonly status: 'published';
  readonly publishedAt: string;
  readonly effectiveAt: string;
  readonly title: string;
  readonly sections: readonly LegalSection[];
}

export interface LegalReference {
  readonly url: string;
  readonly sha256: string;
  readonly bytes: number;
  readonly publishedAt: string;
  readonly effectiveAt: string;
}

export interface LegalVersion {
  readonly version: string;
  readonly languages: Readonly<Record<string, LegalReference>>;
}

export interface LegalCatalog {
  readonly currentVersion: string | null;
  readonly versions: readonly LegalVersion[];
}

export interface LegalManifest {
  readonly schemaVersion: 1;
  readonly documents: Readonly<Record<LegalDocumentKind, LegalCatalog>>;
}

export interface LegalEditionSummary {
  readonly version: string;
  readonly publishedAt: string;
  readonly effectiveAt: string;
  readonly isCurrent: boolean;
}

export type LegalResult =
  | { readonly kind: 'loading' }
  | { readonly kind: 'unpublished'; readonly editions: readonly LegalEditionSummary[] }
  | { readonly kind: 'not-found'; readonly editions: readonly LegalEditionSummary[] }
  | { readonly kind: 'error' }
  | {
      readonly kind: 'available';
      readonly document: LegalDocument;
      readonly isCurrent: boolean;
      readonly sha256: string;
      readonly editions: readonly LegalEditionSummary[];
    };
