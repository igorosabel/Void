import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-not-found',
  imports: [RouterLink, TranslatePipe],
  template: `
    <h1>{{ 'public.notFound.title' | translate }}</h1>

    <p>{{ 'public.notFound.description' | translate }}</p>

    <a routerLink="/">{{ 'public.notFound.backHome' | translate }}</a>
  `,
  styles: `
    :host {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: var(--vui-space-4);
      padding: var(--vui-space-6);
    }
  `,
})
export default class NotFound {}
