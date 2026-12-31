# ATHENA

A private research terminal for Indian equities and IPOs. The first milestone establishes a modular monolith with a Next.js App Router UI, a Python/FastAPI API, PostgreSQL persistence boundaries, and local simulated fixtures. It does not provide investment advice or real-money trading.

## Quick start

- `cd apps/api && python -m venv .venv && . .venv/bin/activate && pip install -e '.[dev]' && uvicorn app.main:app --reload`
- In another shell: `cd apps/web && npm ci && npm run dev`
- API health: `http://localhost:8000/api/health`; UI: `http://localhost:3000`.
- Optional persistence: set `DATABASE_URL` to a PostgreSQL SQLAlchemy URL. Alembic commands are in `apps/api/alembic.ini`.

See [ARCHITECTURE.md](ARCHITECTURE.md), [DATA_SOURCES.md](DATA_SOURCES.md), [SECURITY.md](SECURITY.md), and [PROGRESS.md](PROGRESS.md). Simulated content is labelled in the UI and must never be represented as current market information.
