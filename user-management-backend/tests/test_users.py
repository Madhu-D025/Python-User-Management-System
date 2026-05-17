def test_create_user(client):
    response = client.post('/api/users', json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Test User"
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_create_duplicate_user(client):
    response = client.post('/api/users', json={
        "name": "Another User",
        "email": "test@example.com",
        "password": "password123"
    })
    assert response.status_code == 409

def test_get_users_unauthorized(client):
    response = client.get('/api/users')
    assert response.status_code == 401
