def test_cadastro(client):
    response = client.post("/api/auth/cadastro", json={
        "nome": "Teste User",
        "email": "teste@email.com",
        "senha": "senha123"
    })
    assert response.status_code == 201
    data = response.json()
    assert "access_token" in data
    assert data["usuario"]["email"] == "teste@email.com"

def test_login(client):
    client.post("/api/auth/cadastro", json={
        "nome": "Teste User",
        "email": "teste@email.com",
        "senha": "senha123"
    })
    response = client.post("/api/auth/login", json={
        "email": "teste@email.com",
        "senha": "senha123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_credenciais_invalidas(client):
    response = client.post("/api/auth/login", json={
        "email": "naoexiste@email.com",
        "senha": "errada"
    })
    assert response.status_code == 401
