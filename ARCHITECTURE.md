# Architecture

ATHENA is a modular monolith. `apps/web` is the Next.js presentation layer. `apps/api` owns HTTP contracts, domain rules, provider adapters, and persistence. PostgreSQL is the transactional system of record; SQLAlchemy models and Alembic migrations define its schema. DuckDB and Parquet are reserved for local analytical workloads and immutable source snapshots, not an independently deployed service.

Modules: market data, instruments/watchlists, fundamentals/technicals, forecasting/regimes, IPO intelligence, research/backtests/risk, paper trading, and portfolio analytics. Modules communicate through typed Python services and explicit API schemas. Provider interfaces isolate exchange/filing ingestion from application logic. Store provenance, timestamps, currency, adjustment policy, and quality status with observations. The browser consumes API responses; it must not connect directly to providers or the database.

Initial vertical slice: health endpoint and a labelled simulated market overview. Database URL is optional for health/UI smoke checks; persistence and migrations require PostgreSQL. Future chart pages should use TradingView Lightweight Charts fed by sourced OHLCV; no fabricated production candles.
