from fastapi import APIRouter, HTTPException
from app.services.brinquedoteca_service import BrinquedotecaService

router = APIRouter()
service = BrinquedotecaService()


@router.post("/criancas")
def cadastrar_crianca(dados: dict):
    try:
        crianca = service.cadastrar_crianca(
            dados["id"],
            dados["nome"],
            dados["idade"]
        )

        return crianca.__dict__

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
