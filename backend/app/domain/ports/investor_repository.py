from abc import ABC, abstractmethod

from app.domain.models.extrato import ExtratoResponse
from app.domain.models.home import InvestorHome


class InvestorRepository(ABC):
    """Porta de acesso aos dados consolidados do investidor.

    Adapters concretos vivem em `app.adapters.outbound`.
    """

    @abstractmethod
    def get_home(self, cpf: str) -> InvestorHome | None:
        """Retorna o snapshot Home do CPF ou `None` se não existir."""

    @abstractmethod
    def get_extrato(self, cpf: str) -> ExtratoResponse | None:
        """Retorna o extrato completo do CPF ou `None` se não existir."""
