from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.adapters.outbound.json_investor_repository import JsonInvestorRepository

app = FastAPI(title="Jornada do Investidor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Wiring/DI: instância única do adapter (plan §7.1).
# `backend/data` resolvido relativo a este arquivo para independer do CWD.
repo = JsonInvestorRepository(base_dir=Path(__file__).resolve().parent.parent / "data")


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/home/{cpf}")
def get_home(cpf: str):
    home = repo.get_home(cpf)
    if home is None:
        return JSONResponse(
            status_code=404,
            content={"erro": "CPF não encontrado", "cpf": cpf},
        )
    return home


@app.get("/api/extrato/{cpf}")
def get_extrato(cpf: str):
    extrato = repo.get_extrato(cpf)
    if extrato is None:
        return JSONResponse(
            status_code=404,
            content={"erro": "CPF não encontrado", "cpf": cpf},
        )
    return extrato
