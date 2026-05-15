from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_post_crianca():
    response = client.post(
        "/criancas",
        json={
            "id": 1,
            "nome": "Lucas",
            "idade": 8
        }
    )

    assert response.status_code == 200
    assert response.json()["nome"] == "Lucas"
