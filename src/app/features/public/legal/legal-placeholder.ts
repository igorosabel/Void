import { Component, input, InputSignal } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-legal-placeholder',
  imports: [TranslatePipe],
  template: `
    <h1>{{ headingKey() | translate }}</h1>

    <p>{{ 'public.legal.pending' | translate }}</p>
  `,
  styles: `
    :host {
      display: block;
      padding: var(--vui-space-6);
    }

    p {
      margin-top: var(--vui-space-4);
    }
  `,
})
export default class LegalPlaceholder {
  readonly headingKey: InputSignal<string> = input.required<string>();
}
