import {
  afterNextRender,
  Component,
  computed,
  ElementRef,
  inject,
  Injector,
  input,
  InputSignal,
  OnChanges,
  Signal,
  SimpleChange,
  SimpleChanges,
  viewChild,
} from '@angular/core';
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
export default class LegalPage implements OnChanges {
  readonly documentKind: InputSignal<LegalDocumentKind> = input.required<LegalDocumentKind>();
  readonly headingKey: InputSignal<string> = input.required<string>();
  readonly version: InputSignal<string | undefined> = input<string>();

  private readonly injector: Injector = inject(Injector);
  private readonly heading: Signal<ElementRef<HTMLHeadingElement>> =
    viewChild.required<ElementRef<HTMLHeadingElement>>('legalHeading');
  private readonly documents: LegalDocumentService = inject(LegalDocumentService);
  private readonly request: Signal<LegalRequest> = computed((): LegalRequest => ({
    kind: this.documentKind(),
    version: this.version(),
  }));

  protected readonly state: Signal<LegalResult> = toSignal(
    toObservable(this.request).pipe(
      switchMap((request: LegalRequest): Observable<LegalResult> => this.documents.load(request.kind, request.version).pipe(
        startWith<LegalResult>({ kind: 'loading' }),
      )),
    ),
    { initialValue: { kind: 'loading' } },
  );

  ngOnChanges(changes: SimpleChanges): void {
    const change: SimpleChange | undefined = changes['version'];
    if (!change || change.firstChange) {
      return;
    }

    afterNextRender(
      {
        write: (): void => {
          this.heading().nativeElement.focus({ preventScroll: true });
        },
      },
      { injector: this.injector },
    );
  }
}
