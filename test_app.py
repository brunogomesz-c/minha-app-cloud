from app import app


def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
    # Falha intencional do Lab 2: valor errado de proposito para provar que a CI barra o deploy.
    assert resp.get_json()["aluno_id"] == "aluno-9999"
