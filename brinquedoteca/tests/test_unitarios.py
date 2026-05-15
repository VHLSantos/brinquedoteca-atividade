import pytest

from app.domain.crianca import Crianca
from app.domain.brinquedo import Brinquedo


def test_crianca_nome_vazio():
    with pytest.raises(ValueError):
        Crianca(1, "", 10)


def test_brinquedo_faixa_etaria_invalida():
    with pytest.raises(ValueError):
        Brinquedo(1, "Carrinho", 0)
