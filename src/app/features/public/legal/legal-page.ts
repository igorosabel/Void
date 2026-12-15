import { Component, computed, inject, input, InputSignal, Signal } from '@angular/core';
import { toObservable, toSignal } from '@angular/core/rxjs-interop';
import { RouterLink } from '@angular/router';
import { LegalDocumentKind, LegalResult } from '@app/features/public/legal/legal-document.models';
import LegalDocumentService from '@app/features/public/legal/legal-document.service';
import { TranslatePipe } from '@ngx-translate/core';
import { Observable, startWith, switchMap } from 'rxjs';

interface LegalRequest {
  readonly kind: LegalDocumentKind;
  readonly version: string | undefined;
}

@Component({
  selector: 'app-legal-page',
  imports: [RouterLink, TranslatePipe],
  templateUrl: './legal-page.html',
  styleUrl: './legal-page.scss',
})
export default class LegalPage {
  readonly documentKind: InputSignal<LegalDocumentKind> = input.required<LegalDocumentKind>();
  readonly headingKey: InputSignal<string> = input.required<string>();
  readonly version: InputSignal<string | undefined> = input<string>();

  private readonly documents: LegalDocumentService = inject(LegalDocumentService);
  private readonly request: Signal<LegalRequest> = computed((): LegalRequest => ({
    kind: this.documentKind(),
    version: this.version(),
  }));

  protected readonly state: Signal<LegalResult> = toSignal(
    toObservable(this.request).pipe(
      switchMap((request: LegalRequest): Observable<LegalResult> =>
        this.documents
          .load(request.kind, request.version)
          .pipe(startWith<LegalResult>({ kind: 'loading' })),
      ),
    ),
    { initialValue: { kind: 'loading' } },
  );
}
