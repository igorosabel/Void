import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import Home from '@app/features/public/home/home';
import { provideTranslateService, TranslateService } from '@ngx-translate/core';
import { firstValueFrom } from 'rxjs';
import { beforeEach, describe, expect, it } from 'vitest';

describe('Home', (): void => {
  beforeEach(async (): Promise<void> => {
    await TestBed.configureTestingModule({
      imports: [Home],
      providers: [provideRouter([]), provideTranslateService({})],
    }).compileComponents();

    const translateService: TranslateService = TestBed.inject(TranslateService);

    translateService.setTranslation('es', {
      public: {
        brand: {
          name: 'Void Universe',
        },
        navigation: {
          github: 'GitHub',
        },
        home: {
          hero: {
            title: 'El universo está por descubrir.',
            subtitle: 'Hero subtitle',
            status: 'Próximamente',
            description: 'Hero description',
            metadata: 'Hero metadata',
            discover: 'Descubre el universo',
          },
          history: {
            title: 'La Gran Ruptura',
            subtitle: 'History subtitle',
            paragraph1: 'First paragraph',
            paragraph2: 'Second paragraph',
            closing: 'History closing',
          },
          pillars: {
            title: 'Cuatro pilares',
            resources: {
              title: 'Recursos',
              description: 'Resources description',
            },
            trade: {
              title: 'Comercio',
              description: 'Trade description',
            },
            exploration: {
              title: 'Exploración',
              description: 'Exploration description',
            },
            combat: {
              title: 'Combate',
              description: 'Combat description',
            },
          },
        },
      },
    });

    await firstValueFrom(translateService.use('es'));
  });

  it('should create the home page', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    expect(fixture.componentInstance).toBeTruthy();
  });

  it('should render the translated main heading', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;

    const heading: HTMLHeadingElement | null = element.querySelector('h1');

    expect(element.querySelectorAll('h1')).toHaveLength(1);

    expect(heading?.textContent?.trim()).toBe('El universo está por descubrir.');
  });

  it('should render the responsive official logo', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;

    const image: HTMLImageElement | null = element.querySelector('#hero img.hero-logo');

    expect(image).not.toBeNull();
    expect(image?.getAttribute('alt')).toBe('Void Universe');

    expect(image?.getAttribute('src')).toBe('/assets/landing/branding/logo-640.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-320.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-640.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-1280.webp');

    expect(image?.getAttribute('width')).toBe('640');
    expect(image?.getAttribute('height')).toBe('213');
    expect(image?.getAttribute('sizes')).toBeTruthy();
  });

  it('should render the history section', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;

    const history: HTMLElement | null = element.querySelector('#history');

    expect(history).not.toBeNull();

    expect(history?.querySelector('h2')?.textContent?.trim()).toBe('La Gran Ruptura');
  });

  it('should render the four pillars in the approved order', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;

    const pillars: HTMLElement | null = element.querySelector('#pillars');

    expect(pillars).not.toBeNull();

    expect(pillars?.querySelector('h2')?.textContent?.trim()).toBe('Cuatro pilares');

    const cards: HTMLElement[] = Array.from(
      element.querySelectorAll<HTMLElement>('#pillars article'),
    );

    expect(cards).toHaveLength(4);

    const titles: string[] = cards.map(
      (card: HTMLElement): string => card.querySelector('h3')?.textContent?.trim() ?? '',
    );

    expect(titles).toEqual(['Recursos', 'Comercio', 'Exploración', 'Combate']);
  });
});
