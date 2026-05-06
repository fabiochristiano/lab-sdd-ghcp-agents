from typing import Literal

from pydantic import BaseModel


class MovimentacaoExtrato(BaseModel):
    data: str
    dataExtenso: str
    tipo: str
    produto: str
    instituicao: str
    quantidade: float
    precoUnitario: float
    valorTotal: float
    natureza: Literal["ENTRADA", "SAIDA"]


class ExtratoResponse(BaseModel):
    cpf: str
    nome: str
    referencia: str
    movimentacoes: list[MovimentacaoExtrato]
