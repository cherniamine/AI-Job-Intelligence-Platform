# Frontend (Angular)

| Command | Purpose |
|---|---|
| `npm ci` | Install the locked dependencies |
| `npm start` | Dev server on http://localhost:4200, proxying `/api` to port 8000 |
| `npm run lint` | ESLint |
| `npm run format:check` | Prettier |
| `npm test -- --watch=false` | Unit tests (Vitest) |
| `npm run build` | Production build |
| `npm run e2e` | Playwright smoke test against a running stack (`E2E_BASE_URL`) |

For the first E2E run, install the browser with `npx playwright install chromium`.
