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
import { RouterOutlet } from '@angular/router';
import PublicFooter from '@app/features/public/layout/footer/public-footer';
import PublicHeader from '@app/features/public/layout/header/public-header';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-public-layout',
  imports: [RouterOutlet, PublicHeader, PublicFooter, TranslatePipe],
  templateUrl: './public-layout.html',
  styleUrl: './public-layout.scss',
})
export default class PublicLayout {
  private readonly injector: Injector = inject(Injector);
  private readonly location: Location = inject(Location);

  private readonly mainContent: Signal<ElementRef<HTMLElement>> =
    viewChild.required<ElementRef<HTMLElement>>('mainContent');

  private pageActivated: boolean = false;

  protected get skipLinkHref(): string {
    return `${this.location.path() || '/'}#main-content`;
  }

  protected skipToContent(event: MouseEvent): void {
    event.preventDefault();

    const element: HTMLElement = this.mainContent().nativeElement;

    element.focus({ preventScroll: true });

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
}
