/** Mirrors the backend `SystemStatus` schema (backend/app/schemas/health.py). */
export interface ComponentCheck {
  name: 'database' | 'pgvector' | 'migrations';
  status: 'ok' | 'error';
  detail: string;
  latency_ms: number | null;
}

export interface SystemStatus {
  status: 'ok' | 'degraded';
  version: string;
  environment: string;
  checked_at: string;
  checks: ComponentCheck[];
}
