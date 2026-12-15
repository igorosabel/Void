import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import App from '@app/app';
import { beforeEach, describe, expect, it } from 'vitest';

describe('App', (): void => {
  beforeEach(async (): Promise<void> => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [provideRouter([])],
    }).compileComponents();
  });

  it('should create the application', (): void => {
    const fixture: ComponentFixture<App> =
      TestBed.createComponent(App);

    expect(fixture.componentInstance).toBeTruthy();
  });

  it('should render the accessible application title', (): void => {
    const fixture: ComponentFixture<App> =
      TestBed.createComponent(App);

    fixture.detectChanges();

    const element: HTMLElement =
      fixture.nativeElement as HTMLElement;

    const image: HTMLImageElement | null =
      element.querySelector('h1 img');

    expect(image).not.toBeNull();
    expect(image?.getAttribute('alt')).toBe('Void Universe');
  });

  it('should render the responsive official logo', (): void => {
    const fixture: ComponentFixture<App> =
      TestBed.createComponent(App);

    fixture.detectChanges();

    const element: HTMLElement =
      fixture.nativeElement as HTMLElement;

    const image: HTMLImageElement | null =
      element.querySelector('h1 img');

    expect(image?.getAttribute('src')).toBe(
      '/assets/landing/branding/logo-640.webp',
    );

    expect(image?.getAttribute('srcset')).toContain(
      '/assets/landing/branding/logo-320.webp',
    );

    expect(image?.getAttribute('srcset')).toContain(
      '/assets/landing/branding/logo-640.webp',
    );

    expect(image?.getAttribute('srcset')).toContain(
      '/assets/landing/branding/logo-1280.webp',
    );

    expect(image?.getAttribute('width')).toBe('640');
    expect(image?.getAttribute('height')).toBe('213');
    expect(image?.getAttribute('sizes')).toBeTruthy();
  });
});