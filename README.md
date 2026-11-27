# AI Job Intelligence Platform

*Intelligent job market analytics, CV matching, career intelligence and agentic AI — running locally.*

> **Project status: Phase 1 (foundation).** The platform does not yet ingest jobs, analyse CVs or
> run any AI model. This README only describes what exists; see the [roadmap](docs/roadmap.md).

![System status page](docs/screenshots/system-status-dark.png)

## What works today

| Capability | Status |
|---|---|
| FastAPI backend: configuration, structured JSON logs, request IDs, uniform errors | Implemented, tested |
| Liveness, readiness and system status endpoints | Implemented, tested |
| PostgreSQL + pgvector with Alembic migrations | Implemented, tested on PostgreSQL 16 / pgvector 0.6.0 |
| Angular interface showing live system status (dark and light themes) | Implemented, tested |
| Docker Compose stack and GitHub Actions CI | Written, **not yet run** ([why](docs/phases/phase-1-report.md)) |
| Data pipeline, analytics, CV parsing, matching, RAG, agent | Not started |

## Architecture

```mermaid
flowchart LR
    B[Browser] --> N[nginx + Angular]
    N -->|/api, /health| A[FastAPI]
    A --> D[(PostgreSQL + pgvector)]
    M[Alembic migrate job] --> D
```

Target architecture: [docs/architecture/overview.md](docs/architecture/overview.md).

## Run with Docker

Requirements: Docker with Compose v2.

```bash
cp .env.example .env        # PowerShell: Copy-Item .env.example .env
# edit .env and set POSTGRES_PASSWORD
docker compose up -d --build
```

| URL | Content |
|---|---|
| http://localhost:4200 | Web interface |
| http://localhost:8000/api/docs | API documentation (Swagger UI assets need Internet access) |
| http://localhost:8000/health/ready | Readiness probe |

All ports are bound to `127.0.0.1` only: the application has no authentication.

## Local development

Requirements: Python 3.12, Node.js 22.22.3+ and PostgreSQL 16 with pgvector
(`docker compose up -d db` provides it). Commands below start from the repository root
and read the root `.env` file.

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.lock
alembic upgrade head
uvicorn app.main:create_app --factory --reload --no-access-log
```

Frontend, in a second terminal:

```bash
cd frontend/angular-app
npm ci
npm start                   # http://localhost:4200, proxies /api to port 8000
```

## Quality checks

```bash
cd backend
ruff check . && ruff format --check . && mypy
pytest                      # needs PostgreSQL; use -m "not integration" without it

cd ../frontend/angular-app
npm run lint && npm run format:check
npm test -- --watch=false
npm run build
npm run e2e                 # needs the running stack; see frontend/angular-app/README.md
```

Integration tests create and drop their own temporary database; they never touch your data.
The database role needs permission to create databases and the `vector` extension (the Docker
default user has both).

## Configuration

All settings come from environment variables, documented in [.env.example](.env.example).

## Troubleshooting

| Symptom | Fix |
|---|---|
| `Set POSTGRES_PASSWORD in .env` | Create `.env` from `.env.example` |
| Port 5432, 8000 or 4200 already in use | Change `POSTGRES_PORT`, `BACKEND_PORT` or `FRONTEND_PORT` in `.env` |
| Password rejected after editing `.env` | The password is stored when the volume is created. To reset **and erase local data**: `docker compose down -v` |
| Status page shows "Degraded" | Read the failing row, then `docker compose logs backend migrate db` |

## Documentation

- [Phase 0 audit](docs/audit/phase-0-audit.md) (French)
- [Architecture](docs/architecture/overview.md) (French)
- [Roadmap and acceptance criteria](docs/roadmap.md) (French)
- [Risk register](docs/risks.md) (French)
- [Architecture decisions](docs/decisions/) (French)
- [Security](docs/security/security.md) (French)
- [Phase 1 report](docs/phases/phase-1-report.md) (French)

## Known limitations

- No business feature yet.
- No authentication or rate limiting; local single-user use only.
- Docker image tags are not pinned by digest.
- No licence has been chosen yet.
