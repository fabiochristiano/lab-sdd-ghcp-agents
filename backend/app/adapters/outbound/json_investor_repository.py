import json
from pathlib import Path

from app.domain.models.extrato import ExtratoResponse
from app.domain.models.home import InvestorHome
from app.domain.ports.investor_repository import InvestorRepository


class JsonInvestorRepository(InvestorRepository):
    """Adapter que lê o snapshot de homologação em `<base_dir>/<cpf>/{home,extrato}.json`."""

    def __init__(self, base_dir: Path) -> None:
        self._base_dir = base_dir

    def get_home(self, cpf: str) -> InvestorHome | None:
        path = self._base_dir / cpf / "home.json"
        if not path.is_file():
            return None
        with path.open("r", encoding="utf-8") as f:
            payload = json.load(f)
        return InvestorHome.model_validate(payload)

    def get_extrato(self, cpf: str) -> ExtratoResponse | None:
        path = self._base_dir / cpf / "extrato.json"
        if not path.is_file():
            return None
        with path.open("r", encoding="utf-8") as f:
            payload = json.load(f)
        extrato = ExtratoResponse.model_validate(payload)
        extrato.movimentacoes.sort(key=lambda m: m.data, reverse=True)
        return extrato
