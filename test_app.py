from app import app

client = app.test_client()

def test_health():
    response = client.get('/health')
    assert response.status_code == 200

def test_users():
    response = client.get('/users')
    assert response.status_code == 200