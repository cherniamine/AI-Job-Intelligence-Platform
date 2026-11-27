import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: 'system',
    title: 'System status · AI Job Intelligence',
    loadComponent: () =>
      import('./features/system-status/system-status-page').then((m) => m.SystemStatusPage),
  },
  { path: '', pathMatch: 'full', redirectTo: 'system' },
  { path: '**', redirectTo: 'system' },
];
