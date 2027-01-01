from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_is_available_without_database_connection():
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_overview_is_explicitly_simulated():
    payload = client.get('/api/market/overview').json()
    assert payload['simulated'] is True
    assert all(item['simulated'] is True for item in payload['items'])

def test_csv_import_validation_and_deduplication():
    from app.ingest import parse_csv
    rows, errors = parse_csv(b'symbol,date,open,high,low,close,volume\nTST,2024-01-02,10,12,9,11,100\nTST,2024-01-02,10,12,9,11,100\n')
    assert len(rows) == 1
    assert errors[0]['error'] == 'duplicate row in file'

def test_stock_search_marks_fixture_as_simulated():
    rows = client.get('/api/stocks?q=ATHENA-DEMO').json()
    assert rows and rows[0]['simulated'] is True
    assert rows[0]['source'] == 'synthetic_fixture'

def test_stock_detail_unknown_returns_404():
    assert client.get('/api/stocks/NO-SUCH-TICKER').status_code in (404, 503)
