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

def test_contagem_comentarios_na_listagem(client):
    token = _get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    # Cria uma demanda
    response = client.post(
        "/api/demandas/",
        json={"titulo": "Demanda com comentários"},
        headers=headers,
    )
    assert response.status_code == 201

    demanda_id = response.json()["id"]

    # Verifica que a demanda começa sem comentários
    response = client.get("/api/demandas/", headers=headers)
    assert response.status_code == 200

    demanda = next(
        d for d in response.json() if d["id"] == demanda_id
    )
    assert demanda["total_comentarios"] == 0

    # Adiciona dois comentários
    for texto in ["Primeiro comentário", "Segundo comentário"]:
        response = client.post(
            "/api/comentarios/",
            json={
                "demanda_id": demanda_id,
                "texto": texto,
            },
            headers=headers,
        )
        assert response.status_code == 201

    # Verifica que a listagem retorna a contagem correta
    response = client.get("/api/demandas/", headers=headers)
    assert response.status_code == 200

    demanda = next(
        d for d in response.json() if d["id"] == demanda_id
    )
    assert demanda["total_comentarios"] == 2
