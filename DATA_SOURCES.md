# Data sources and provenance

| Domain | First-party sources to evaluate | Integration rule |
|---|---|---|
| NSE market data | NSE India official market-data products/notices | Confirm subscription, API rights, redistribution and rate limits; no website scraping workaround. |
| BSE market data | BSE India official market-data products/notices | Confirm feed entitlement and use terms. |
| IPOs and filings | NSE/BSE issuer and IPO disclosure pages; issuer offer documents; SEBI filings/rules | Retain canonical document/page URL, published time, fetched time and document hash. |
| Macro/reference | RBI and other relevant government publishers | Record release date, revision status, units and source. |

Canonical starting points: `https://www.nseindia.com/`, `https://www.bseindia.com/`, `https://www.sebi.gov.in/`, `https://www.rbi.org.in/`. These are source directories, not promises of free machine-readable access. No paid API is required by the foundation. Fixtures are synthetic and isolated under `apps/api/app/fixtures`.

Every observation should include `source`, `observed_at`, and a freshness/quality state. Never infer missing values or fabricate current prices. Historical imports must record file identity and adjustment assumptions.
