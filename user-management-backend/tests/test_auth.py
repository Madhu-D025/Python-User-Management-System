def test_login_success(client):
    client.post('/api/users', json={
        "name": "Auth User",
        "email": "auth@example.com",
        "password": "password123"
    })

    response = client.post('/api/auth/login', json={
        "email": "auth@example.com",
        "password": "password123"
    })
    assert response.status_code == 200
    data = response.get_json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_failure(client):
    response = client.post('/api/auth/login', json={
        "email": "auth@example.com",
        "password": "wrongpassword"
    })
    assert response.status_code == 401
