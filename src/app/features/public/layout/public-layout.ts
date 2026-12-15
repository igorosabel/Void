import { Location } from '@angular/common';
import {
  afterNextRender,
  Component,
  ElementRef,
  inject,
  Injector,
  Signal,
  viewChild,
} from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { Router, Event as RouterEvent, RouterOutlet, Scroll } from '@angular/router';
import PublicFooter from '@app/features/public/layout/footer/public-footer';
import PublicHeader from '@app/features/public/layout/header/public-header';
import { TranslatePipe } from '@ngx-translate/core';
import { filter } from 'rxjs';

@Component({
  selector: 'app-public-layout',
  imports: [RouterOutlet, PublicHeader, PublicFooter, TranslatePipe],
  templateUrl: './public-layout.html',
  styleUrl: './public-layout.scss',
})
export default class PublicLayout {
  private readonly injector: Injector = inject(Injector);
  private readonly location: Location = inject(Location);
  private readonly router: Router = inject(Router);

  private readonly mainContent: Signal<ElementRef<HTMLElement>> =
    viewChild.required<ElementRef<HTMLElement>>('mainContent');

  private pageActivated: boolean = false;
  private lastAnchor: string | null = null;

  constructor() {
    this.router.events
      .pipe(
        filter((event: RouterEvent): event is Scroll => event instanceof Scroll),
        takeUntilDestroyed(),
      )
      .subscribe((event: Scroll): void => {
        this.onRouterScroll(event);
      });
  }

  protected get skipLinkHref(): string {
    return `${this.location.path() || '/'}#main-content`;
  }

  protected skipToContent(event: MouseEvent): void {
    event.preventDefault();

    const element: HTMLElement = this.mainContent().nativeElement;

    element.focus({
      preventScroll: true,
    });

    element.scrollIntoView({
      behavior: 'auto',
      block: 'start',
    });
  }

  protected onPageActivated(): void {
    if (!this.pageActivated) {
      this.pageActivated = true;
      return;
    }

    afterNextRender(
      {
        write: (): void => {
          this.mainContent().nativeElement.focus({
            preventScroll: true,
          });
        },
      },
      {
        injector: this.injector,
      },
    );
  }

  private onRouterScroll(event: Scroll): void {
    const previousAnchor: string | null = this.lastAnchor;

    this.lastAnchor = event.anchor;

    const main: HTMLElement = this.mainContent().nativeElement;

    if (event.anchor) {
      const sections: HTMLElement[] = Array.from(
        main.querySelectorAll<HTMLElement>('section[id][tabindex="-1"]'),
      );

      const target: HTMLElement | undefined = sections.find(
        (section: HTMLElement): boolean => section.id === event.anchor,
      );

      target?.focus({
        preventScroll: true,
      });

      return;
    }

    if (previousAnchor !== null) {
      main.focus({
        preventScroll: true,
      });
    }
  }
}
