from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.fixtures.simulated import DATA
from app.core.config import DATABASE_URL

app = FastAPI(title="ATHENA Research API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["GET"], allow_headers=["*"])

@app.get("/api/health")
def health():
    return {"status": "ok", "database_configured": bool(DATABASE_URL), "mode": "development"}

@app.get("/api/market/overview")
def market_overview():
    return {"simulated": True, "source": "synthetic_fixture", "items": DATA}
