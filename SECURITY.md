# Security and financial boundaries

- No real-money trading, broker credentials, or automatic IPO applications.
- Never commit secrets. Use environment variables locally and secret storage in hosted environments.
- Validate uploads by size, encoding, columns, numeric ranges and dates; reject malformed rows with actionable errors. Treat CSV content as untrusted.
- Keep database credentials server-side; use least privilege and parameterized ORM queries.
- Preserve market data licensing, access controls and provenance. Do not scrape protected endpoints or bypass controls.
- Mark all synthetic data as simulated in API payloads and UI. No fabricated real-market values, return guarantees, or personalized investment advice.
- Forecasting/backtests must avoid lookahead, survivorship and random temporal splits; include costs and risk controls before any performance claims.
