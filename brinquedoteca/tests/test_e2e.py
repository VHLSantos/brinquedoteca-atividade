from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_fluxo_completo_emprestimo():

    client.post(
        "/criancas",
        json={
            "id": 1,
            "nome": "Maria",
            "idade": 7
        }
    )

    client.post(
        "/brinquedos",
        json={
            "codigo": 1,
            "nome": "Boneca",
            "faixa_etaria": 5
        }
    )

    response = client.post(
        "/emprestimos",
        json={
            "id": 1,
            "crianca_id": 1,
            "brinquedo_codigo": 1
        }
    )

    assert response.status_code == 200

    devolver = client.put(
        "/emprestimos/1/devolver"
    )

    assert devolver.status_code == 200
    assert devolver.json()["devolvido"] is True
