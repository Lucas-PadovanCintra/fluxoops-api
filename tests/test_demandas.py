def _get_token(client):
    resp = client.post("/api/auth/cadastro", json={
        "nome": "Test", "email": "test@test.com", "senha": "123456"
    })
    return resp.json()["access_token"]

def test_criar_demanda(client):
    token = _get_token(client)
    response = client.post("/api/demandas/", json={
        "titulo": "Demanda teste",
        "descricao": "Descrição teste",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 201
    assert response.json()["titulo"] == "Demanda teste"

def test_listar_demandas(client):
    token = _get_token(client)
    client.post("/api/demandas/", json={"titulo": "D1"}, headers={"Authorization": f"Bearer {token}"})
    response = client.get("/api/demandas/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert len(response.json()) >= 1

def test_demanda_sem_auth(client):
    response = client.get("/api/demandas/")
    assert response.status_code == 401
