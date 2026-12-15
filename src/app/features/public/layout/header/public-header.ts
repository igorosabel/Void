import { Component, computed, inject, Signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import {
  NavigationEnd,
  PRIMARY_OUTLET,
  Router,
  Event as RouterEvent,
  RouterLink,
  UrlTree,
} from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';
import { filter, map } from 'rxjs';

interface NavigationItem {
  readonly id: string;
  readonly fragment: string | undefined;
  readonly labelKey: string;
}

@Component({
  selector: 'app-public-header',
  imports: [RouterLink, TranslatePipe],
  templateUrl: './public-header.html',
  styleUrl: './public-header.scss',
})
export default class PublicHeader {
  private readonly router: Router = inject(Router);

  private readonly currentUrl: Signal<string> = toSignal(
    this.router.events.pipe(
      filter((event: RouterEvent): event is NavigationEnd => event instanceof NavigationEnd),
      map((event: NavigationEnd): string => event.urlAfterRedirects),
    ),
    {
      initialValue: this.router.url,
    },
  );

  protected readonly activeSection: Signal<string | null> = computed((): string | null => {
    const tree: UrlTree = this.router.parseUrl(this.currentUrl());

    const segmentCount: number = tree.root.children[PRIMARY_OUTLET]?.segments.length ?? 0;

    if (segmentCount > 0) {
      return null;
    }

    return tree.fragment ?? 'hero';
  });

  protected readonly items: readonly NavigationItem[] = [
    {
      id: 'hero',
      fragment: undefined,
      labelKey: 'public.navigation.home',
    },
    {
      id: 'history',
      fragment: 'history',
      labelKey: 'public.navigation.history',
    },
    {
      id: 'pillars',
      fragment: 'pillars',
      labelKey: 'public.navigation.pillars',
    },
    {
      id: 'civilizations',
      fragment: 'civilizations',
      labelKey: 'public.navigation.civilizations',
    },
    {
      id: 'nul-threat',
      fragment: 'nul-threat',
      labelKey: 'public.navigation.nulThreat',
    },
    {
      id: 'ecosystem',
      fragment: 'ecosystem',
      labelKey: 'public.navigation.ecosystem',
    },
    {
      id: 'status',
      fragment: 'status',
      labelKey: 'public.navigation.status',
    },
  ];
}
