import { DatePipe } from '@angular/common';
import { Component, DestroyRef, inject, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { finalize } from 'rxjs';

import { ApiError } from '../../core/api/api-error';
import { ComponentCheck, SystemStatus } from '../../core/api/system-status.model';
import { SystemStatusService } from '../../core/api/system-status.service';

const LABELS: Record<ComponentCheck['name'], string> = {
  database: 'Database',
  pgvector: 'Vector extension',
  migrations: 'Schema migrations',
};

@Component({
  selector: 'app-system-status-page',
  imports: [DatePipe],
  templateUrl: './system-status-page.html',
  styleUrl: './system-status-page.scss',
})
export class SystemStatusPage {
  private readonly service = inject(SystemStatusService);
  private readonly destroyRef = inject(DestroyRef);

  protected readonly labels = LABELS;
  protected readonly loading = signal(false);
  protected readonly status = signal<SystemStatus | null>(null);
  protected readonly error = signal<string | null>(null);

  constructor() {
    this.refresh();
  }

  protected refresh(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service
      .getStatus()
      .pipe(
        finalize(() => this.loading.set(false)),
        takeUntilDestroyed(this.destroyRef),
      )
      .subscribe({
        next: (status) => this.status.set(status),
        error: (error: unknown) => {
          // Stale results are removed so they are never shown as current.
          this.status.set(null);
          this.error.set(
            error instanceof ApiError ? error.message : 'The API did not answer in time.',
          );
        },
      });
  }
}
