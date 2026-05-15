from fastapi import APIRouter, HTTPException
from app.services.brinquedoteca_service import BrinquedotecaService

router = APIRouter()
service = BrinquedotecaService()


@router.post("/emprestimos")
def realizar_emprestimo(dados: dict):
    try:
        emprestimo = service.realizar_emprestimo(
            dados["id"],
            dados["crianca_id"],
            dados["brinquedo_codigo"]
        )

        return emprestimo.__dict__

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/emprestimos/{emprestimo_id}/devolver")
def devolver_brinquedo(emprestimo_id: int):
    try:
        return service.devolver_brinquedo(emprestimo_id)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
