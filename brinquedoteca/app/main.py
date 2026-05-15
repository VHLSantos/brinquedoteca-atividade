from fastapi import FastAPI

from app.routes.criancas import router as criancas_router
from app.routes.brinquedos import router as brinquedos_router
from app.routes.emprestimos import router as emprestimos_router

app = FastAPI(title="API Brinquedoteca")

app.include_router(criancas_router)
app.include_router(brinquedos_router)
app.include_router(emprestimos_router)
