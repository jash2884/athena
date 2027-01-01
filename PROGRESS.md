# Progress

## Foundation milestone
- [x] Created dedicated `codex/engineering-foundation` branch from initial `main` commit.
- [x] Added project and safety documentation.
- [x] Added runnable Next.js overview shell and FastAPI health/simulated overview endpoints.
- [x] Added SQLAlchemy/Alembic dependencies, provider contract and API tests.
- [x] Verified `npm ci`, `npm run lint` (two config warnings), `npm run build`, and API `pytest` (2 passed).
- [ ] Add real persistence models/migration, CSV import, detail/watchlist/IPO routes and interactive Lightweight Charts.
- [ ] Browser screenshot review remains outstanding; no configured HTTP preview portal is available in this environment.

## Known boundaries
No production market feeds or real-time data are configured. Simulated fixtures are for development only. Provider availability, access rights and redistribution terms must be confirmed before live ingestion.

## Continued implementation checkpoint
- SQLAlchemy entities cover instruments, OHLCV history, watchlist rows, IPOs and import history; Alembic baseline added.
- CSV API validates rows, reports duplicate rows and persists valid OHLCV plus an import record when PostgreSQL is reachable.
- Added stock search/detail API routes and parser tests.
- API: 3 tests passed. Frontend lint: 0 errors, 1 PostCSS config warning. TypeScript check and Next production build passed.
- Persistence was not tested against a running PostgreSQL service. UI remains the initial dashboard; watchlist UI, chart integration and IPO research routes remain outstanding.
- Frontend now has a searchable instrument table, stock detail route, and a genuine Lightweight Charts candlestick component; all chart data is visibly labelled synthetic demo.
- Frontend lint warnings/errors fixed; current validation/build underway.
- Added persistent watchlist REST endpoints and imported-price history endpoint. These require PostgreSQL; unavailable data is returned as unavailable rather than synthesized.
- Latest API tests remain 3 passed; frontend lint and TypeScript checks pass. PostgreSQL-backed endpoint integration is not yet verified.
- Added persistent watchlist Add action to the stock explorer with explicit database-unavailable feedback.
- Added IPO intelligence unavailable page; it deliberately shows no listings until a verified data source exists.
- Added SQLite schema persistence and uniqueness tests: 5 backend tests pass. This verifies model behavior, not PostgreSQL server connectivity or Alembic against a live PostgreSQL instance.
- Dashboard now loads the persistent watchlist, and supports removing saved entries with an explicit unavailable state when the database cannot be reached.
- Latest frontend production build passed; lint and TypeScript checks passed. Alembic upgrade passed against temporary SQLite. No PostgreSQL daemon/container exists in the environment, so PostgreSQL-specific integration remains unverified.
- Local smoke check: FastAPI `/api/health` and `/api/stocks?q=DEMO` returned HTTP 200; Next.js `/` returned HTTP 200. Browser runtime was unavailable, so screenshot/visual interaction inspection was not completed.
- Added `/api/ready` database probe (503 when DB unavailable); API suite still 5 passed. Local API and web servers each returned successful smoke responses. CUA browser runtime failed to initialize, so no screenshot capture was possible.
- Added IPO application and subscription persistence models plus Alembic revision 0002; upgrade/downgrade verified against temporary SQLite. No actual IPO records are seeded or displayed because no verified source is configured.
- Added IPO list/filter, detail and manual application tracking API contracts. These return honest empty/unavailable states without verified IPO rows and validate lots; 5 backend tests, frontend lint and TypeScript pass.
- Added a Docker Compose PostgreSQL development service and `.env.example`; Docker is installed but no daemon is available in the current environment, so container startup could not be verified.
- IPO calendar and detail routes now consume the IPO API, filter segment, and show explicit loading/unavailable/empty states with source attribution for available records.
- Stock search/detail now merge persisted imported instruments with explicitly simulated demo fixtures; imported symbols expose unavailable price/change fields rather than fabricated values when no history exists.
- Fixed stock explorer rendering for imported symbols with unavailable price/change values; it displays “Unavailable” instead of formatting null as a quote.
- Added CSV validation-only endpoint and pre-import client preview/count feedback; storage occurs only after explicit submit. Backend tests remain green and frontend lint/type checks pass.
- Expanded API regression coverage to 7 passing tests for simulated provenance and unknown stock handling; database connection failures now map to 503 rather than unhandled errors.
- CSV import/preview endpoints reject uploads over 10 MB; persistence normalizes session values to Python dates. API tests: 7 passed.
- PostgreSQL became available and was verified: Alembic upgrade; CSV upload persisted one OHLCV row; duplicate upload was detected; stock detail, history and watchlist endpoints round-tripped the persisted instrument successfully. Browser runtime remains unavailable for screenshot inspection.
