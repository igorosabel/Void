import { ComponentFixture, TestBed } from '@angular/core/testing';
import Home from '@app/features/public/home/home';
import { provideTranslateService, TranslateService } from '@ngx-translate/core';
import { firstValueFrom } from 'rxjs';
import { beforeEach, describe, expect, it } from 'vitest';

describe('Home', (): void => {
  beforeEach(async (): Promise<void> => {
    await TestBed.configureTestingModule({
      imports: [Home],
      providers: [provideTranslateService({})],
    }).compileComponents();

    const translateService: TranslateService = TestBed.inject(TranslateService);

    translateService.setTranslation('es', {
      public: {
        brand: {
          name: 'Void Universe',
        },
      },
    });

    await firstValueFrom(translateService.use('es'));
  });

  it('should create the home page', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    expect(fixture.componentInstance).toBeTruthy();
  });

  it('should render the translated accessible application title', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;
    const image: HTMLImageElement | null = element.querySelector('h1 img');

    expect(image).not.toBeNull();
    expect(image?.getAttribute('alt')).toBe('Void Universe');
  });

  it('should render the responsive official logo', (): void => {
    const fixture: ComponentFixture<Home> = TestBed.createComponent(Home);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;
    const image: HTMLImageElement | null = element.querySelector('h1 img');

    expect(image?.getAttribute('src')).toBe('/assets/landing/branding/logo-640.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-320.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-640.webp');

    expect(image?.getAttribute('srcset')).toContain('/assets/landing/branding/logo-1280.webp');

    expect(image?.getAttribute('width')).toBe('640');
    expect(image?.getAttribute('height')).toBe('213');
    expect(image?.getAttribute('sizes')).toBeTruthy();
  });
});
