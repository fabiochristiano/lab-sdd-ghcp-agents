from pydantic import BaseModel


class ResumoPatrimonial(BaseModel):
    patrimonioTotal: float
    crescimento30DiasValor: float
    crescimento30DiasPercentual: float
    proventos90Dias: float


class CarteiraClasse(BaseModel):
    classe: str
    valor: float
    percentual: float


class EvolucaoPatrimonialItem(BaseModel):
    periodo: str
    rotuloGrafico: str
    rotuloLista: str
    valor: float


class InvestorHome(BaseModel):
    cpf: str
    nome: str
    referencia: str
    resumo: ResumoPatrimonial
    carteira: list[CarteiraClasse]
    evolucaoPatrimonial: list[EvolucaoPatrimonialItem]
