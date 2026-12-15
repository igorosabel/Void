import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import {
  LegalCatalog,
  LegalDocumentKind,
  LegalManifest,
  LegalReference,
  LegalResult,
  LegalVersion,
} from '@app/features/public/legal/legal-document.models';
import {
  decodeLegalJson,
  isLegalVersion,
  parseLegalDocument,
  parseLegalManifest,
  verifyLegalBytes,
} from '@app/features/public/legal/legal-document.validation';
import { catchError, from, map, Observable, of, switchMap } from 'rxjs';

@Injectable({ providedIn: 'root' })
export default class LegalDocumentService {
  private readonly http: HttpClient = inject(HttpClient);

  load(kind: LegalDocumentKind, requestedVersion: string | undefined): Observable<LegalResult> {
    if (requestedVersion !== undefined && !isLegalVersion(requestedVersion)) {
      return of<LegalResult>({ kind: 'not-found' });
    }
    return this.http.get('/legal/manifest.json', { responseType: 'arraybuffer' }).pipe(
      map((bytes: ArrayBuffer): LegalManifest => parseLegalManifest(decodeLegalJson(bytes))),
      switchMap((manifest: LegalManifest): Observable<LegalResult> => {
        const catalog: LegalCatalog = manifest.documents[kind];
        const id: string | null = requestedVersion ?? catalog.currentVersion;
        if (id === null) {
          return of<LegalResult>({ kind: 'unpublished' });
        }
        const edition: LegalVersion | undefined = catalog.versions.find((item: LegalVersion): boolean => item.version === id);
        if (!edition) {
          return of<LegalResult>({ kind: 'not-found' });
        }
        // Spanish is the only supported UI language until a complete second translation exists.
        const ref: LegalReference | undefined = edition.languages['es'];
        if (!ref) {
          return of<LegalResult>({ kind: 'error' });
        }
        return this.http.get(ref.url, { responseType: 'arraybuffer' }).pipe(
          switchMap((bytes: ArrayBuffer): Observable<LegalResult> => from(this.verify(bytes, kind, id, ref, id === catalog.currentVersion))),
        );
      }),
      catchError((): Observable<LegalResult> => of<LegalResult>({ kind: 'error' })),
    );
  }

  private async verify(bytes: ArrayBuffer, kind: LegalDocumentKind, id: string, ref: LegalReference, isCurrent: boolean): Promise<LegalResult> {
    await verifyLegalBytes(bytes, ref);
    return {
      kind: 'available',
      document: parseLegalDocument(decodeLegalJson(bytes), kind, id, 'es', ref),
      isCurrent,
      sha256: ref.sha256,
    };
  }
}
