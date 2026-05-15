from fastapi import APIRouter, HTTPException
from app.services.brinquedoteca_service import BrinquedotecaService

router = APIRouter()
service = BrinquedotecaService()


@router.post("/brinquedos")
def cadastrar_brinquedo(dados: dict):
    try:
        brinquedo = service.cadastrar_brinquedo(
            dados["codigo"],
            dados["nome"],
            dados["faixa_etaria"]
        )

        return brinquedo.__dict__

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
