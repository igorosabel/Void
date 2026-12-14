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
    const fixture: ComponentFixture<App> = TestBed.createComponent(App);

    expect(fixture.componentInstance).toBeTruthy();
  });

  it('should render the application title', (): void => {
    const fixture: ComponentFixture<App> = TestBed.createComponent(App);

    fixture.detectChanges();

    const element: HTMLElement = fixture.nativeElement as HTMLElement;

    const heading: HTMLHeadingElement | null = element.querySelector('h1');

    expect(heading?.textContent?.trim()).toBe('Void Universe');
  });
});
