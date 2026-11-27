import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';

import { App } from './app';

describe('App', () => {
  beforeEach(() => {
    localStorage.clear();
    TestBed.configureTestingModule({ providers: [provideRouter([])] });
  });

  it('renders the product name', async () => {
    const fixture = TestBed.createComponent(App);
    await fixture.whenStable();

    expect((fixture.nativeElement as HTMLElement).textContent).toContain('AI Job Intelligence');
  });

  it('starts dark, toggles to light and remembers the choice', async () => {
    const fixture = TestBed.createComponent(App);
    await fixture.whenStable();
    expect(document.documentElement.dataset['theme']).toBe('dark');

    (fixture.nativeElement as HTMLElement).querySelector('button')?.click();

    expect(document.documentElement.dataset['theme']).toBe('light');
    expect(localStorage.getItem('aij.theme')).toBe('light');
  });
});
