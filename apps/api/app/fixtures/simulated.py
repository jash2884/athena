"""Deterministic development-only records. Never presented as real quotes."""
from datetime import datetime, timezone

DATA = [
    {"symbol": "ATHENA-DEMO", "name": "Simulated Example Industries", "price": 1248.50, "change_pct": 1.32, "volume": 482100, "source": "synthetic_fixture", "observed_at": datetime(2025, 1, 2, tzinfo=timezone.utc).isoformat(), "simulated": True},
    {"symbol": "ATHENA-TEST", "name": "Simulated Sample Technologies", "price": 876.20, "change_pct": -0.47, "volume": 231400, "source": "synthetic_fixture", "observed_at": datetime(2025, 1, 2, tzinfo=timezone.utc).isoformat(), "simulated": True},
]
