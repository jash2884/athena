# ATHENA contributor guide

ATHENA is an Indian-market research and paper-trading platform. Preserve provenance: never label simulated or stale data as live. Never add real-money execution, broker credentials, IPO submission, paid API dependency, guaranteed return language, or time-series leakage.

## Development workflow
- Frontend: `cd apps/web && npm ci && npm run dev`
- API: `cd apps/api && python -m venv .venv`; activate it, then `pip install -e '.[dev]'`; run `uvicorn app.main:app --reload`.
- API checks: `cd apps/api && pytest`
- Frontend checks: `cd apps/web && npm run lint && npm run build`
- PostgreSQL is optional for local UI/API smoke checks; configure `DATABASE_URL` for persistent storage.

Keep provider integrations behind interfaces. All market records must carry source and observed time; simulated fixtures must be visibly labelled. For forecasting, split chronologically and prevent feature/label lookahead. Keep this file and `PROGRESS.md` current.
