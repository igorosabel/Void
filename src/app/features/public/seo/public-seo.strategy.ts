import { DOCUMENT } from '@angular/common';
import { inject, Injectable } from '@angular/core';
import { Meta, Title } from '@angular/platform-browser';
import { RouterStateSnapshot, TitleStrategy } from '@angular/router';
import { TranslateService } from '@ngx-translate/core';

type SeoPage = 'home' | 'terms' | 'privacy' | 'notFound';

@Injectable()
export default class PublicSeoStrategy extends TitleStrategy {
  private readonly document: Document = inject(DOCUMENT);
  private readonly title: Title = inject(Title);
  private readonly meta: Meta = inject(Meta);
  private readonly translate: TranslateService = inject(TranslateService);

  private readonly origin: string = 'https://void.osumi.es';

  override updateTitle(snapshot: RouterStateSnapshot): void {
    const page: SeoPage = this.getPage(snapshot);
    const key: string = `public.seo.${page}`;

    const title: string = this.getText(`${key}.title`, 'Void Universe');
    const description: string = this.getText(`${key}.description`, '');

    this.title.setTitle(title);

    this.meta.updateTag({
      name: 'description',
      content: description,
    });

    this.meta.updateTag({
      name: 'robots',
      content: page === 'home' ? 'index, follow' : 'noindex, follow',
    });

    this.updateCanonical(this.getCanonicalPath(page, snapshot));
  }

  private getPage(snapshot: RouterStateSnapshot): SeoPage {
    switch (this.buildTitle(snapshot)) {
      case 'public.seo.home.title':
        return 'home';

      case 'public.seo.terms.title':
        return 'terms';

      case 'public.seo.privacy.title':
        return 'privacy';

      default:
        return 'notFound';
    }
  }

  private getCanonicalPath(page: SeoPage, snapshot: RouterStateSnapshot): string | null {
    if (page === 'home') {
      return '/';
    }

    if (page === 'notFound') {
      return null;
    }

    if (snapshot.root.queryParamMap.has('version')) {
      return null;
    }

    return `/${page}`;
  }

  private updateCanonical(path: string | null): void {
    const links: NodeListOf<HTMLLinkElement> =
      this.document.head.querySelectorAll<HTMLLinkElement>('link[rel="canonical"]');

    for (const link of links) {
      link.remove();
    }

    if (path === null) {
      return;
    }

    const canonical: HTMLLinkElement = this.document.createElement('link');

    canonical.rel = 'canonical';
    canonical.href = `${this.origin}${path}`;

    this.document.head.appendChild(canonical);
  }

  private getText(key: string, fallback: string): string {
    const value: unknown = this.translate.instant(key);

    return typeof value === 'string' && value !== key ? value : fallback;
  }
}
