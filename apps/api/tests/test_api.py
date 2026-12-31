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
