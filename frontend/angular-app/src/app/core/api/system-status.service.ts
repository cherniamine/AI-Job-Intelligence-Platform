import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, timeout } from 'rxjs';

import { SystemStatus } from './system-status.model';

export const SYSTEM_STATUS_URL = '/api/v1/system/status';
const REQUEST_TIMEOUT_MS = 10_000;

@Injectable({ providedIn: 'root' })
export class SystemStatusService {
  private readonly http = inject(HttpClient);

  getStatus(): Observable<SystemStatus> {
    return this.http.get<SystemStatus>(SYSTEM_STATUS_URL).pipe(timeout(REQUEST_TIMEOUT_MS));
  }
}
