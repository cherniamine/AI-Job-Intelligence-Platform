.PHONY: up down logs db migrate backend frontend test test-backend test-frontend lint e2e hardware

up:            ## Build and start the whole stack
	docker compose up -d --build

down:          ## Stop the stack (data volume is kept)
	docker compose down

logs:
	docker compose logs -f --tail=100

db:            ## Start only PostgreSQL, for local development
	docker compose up -d db

migrate:
	cd backend && alembic upgrade head

backend:
	cd backend && uvicorn app.main:create_app --factory --reload --no-access-log

frontend:
	cd frontend/angular-app && npm start

test: test-backend test-frontend

test-backend:
	cd backend && pytest --cov --cov-report=term-missing

test-frontend:
	cd frontend/angular-app && npm test -- --watch=false

lint:
	cd backend && ruff check . && ruff format --check . && mypy
	cd frontend/angular-app && npm run lint && npm run format:check

e2e:           ## Requires a running stack
	cd frontend/angular-app && npm run e2e

hardware:      ## Report the resources available for local models
	python scripts/check_hardware.py
