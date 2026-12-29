from app import app

ALUNO_ID_ESPERADO = "aluno-5526"


def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
    assert resp.headers.get("X-Service-Id") == ALUNO_ID_ESPERADO


def test_put_invalido_retorna_400():
    client = app.test_client()
    resp = client.put(
        "/itens/aluno-5526-01",
        json={"device_id": "aluno-5526-sensor-01", "valor": 25.0},
        headers={"X-Aluno-Id": ALUNO_ID_ESPERADO},
    )
    assert resp.status_code == 400
    assert resp.headers.get("X-Service-Id") == ALUNO_ID_ESPERADO


def test_put_valido_valida_aluno_id():
    client = app.test_client()
    resp = client.put(
        "/itens/aluno-5526-01",
        json={"nome": "DHT22", "device_id": "aluno-5526-sensor-01", "valor": 25.0},
        headers={"X-Aluno-Id": ALUNO_ID_ESPERADO},
    )
    assert resp.status_code in (200, 201)
    assert resp.headers.get("X-Service-Id") == ALUNO_ID_ESPERADO
    assert resp.get_json()["service"] == ALUNO_ID_ESPERADO
