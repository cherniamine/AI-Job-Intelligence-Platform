import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { ComponentFixture, TestBed } from '@angular/core/testing';

import { apiErrorInterceptor } from '../../core/api/api-error.interceptor';
import { SystemStatus } from '../../core/api/system-status.model';
import { SYSTEM_STATUS_URL } from '../../core/api/system-status.service';
import { SystemStatusPage } from './system-status-page';

const DEGRADED: SystemStatus = {
  status: 'degraded',
  version: '0.1.0',
  environment: 'test',
  checked_at: '2026-01-01T10:00:00Z',
  checks: [
    { name: 'database', status: 'ok', detail: 'PostgreSQL 16', latency_ms: 4.2 },
    { name: 'pgvector', status: 'error', detail: 'Not installed', latency_ms: null },
  ],
};

describe('SystemStatusPage', () => {
  let fixture: ComponentFixture<SystemStatusPage>;
  let http: HttpTestingController;
  let page: HTMLElement;

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [
        provideHttpClient(withInterceptors([apiErrorInterceptor])),
        provideHttpClientTesting(),
      ],
    });
    http = TestBed.inject(HttpTestingController);
    fixture = TestBed.createComponent(SystemStatusPage);
    page = fixture.nativeElement as HTMLElement;
    fixture.detectChanges();
  });

  afterEach(() => http.verify());

  it('shows a loading state and disables the button while checking', () => {
    expect(page.textContent).toContain('Contacting the API');
    expect(page.querySelector('button')?.disabled).toBe(true);
    http.expectOne(SYSTEM_STATUS_URL).flush(DEGRADED);
  });

  it('renders the checks returned by the backend', async () => {
    http.expectOne(SYSTEM_STATUS_URL).flush(DEGRADED);
    await fixture.whenStable();

    expect(page.textContent).toContain('Degraded');
    expect(page.querySelectorAll('tbody tr').length).toBe(2);
    expect(page.textContent).toContain('4.2 ms');
    expect(page.textContent).toContain('Not installed');
  });

  it('shows an error and removes stale results when a later check fails', async () => {
    http.expectOne(SYSTEM_STATUS_URL).flush(DEGRADED);
    await fixture.whenStable();

    page.querySelector('button')?.click();
    http.expectOne(SYSTEM_STATUS_URL).error(new ProgressEvent('error'));
    await fixture.whenStable();

    expect(page.querySelector('[role="alert"]')?.textContent).toContain('could not be reached');
    expect(page.querySelector('table')).toBeNull();
    expect(page.querySelector('button')?.disabled).toBe(false);
  });
});
