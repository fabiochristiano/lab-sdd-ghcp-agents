from abc import ABC, abstractmethod

from app.domain.models.home import InvestorHome


class InvestorRepository(ABC):
    """Porta de acesso aos dados consolidados do investidor.

    Adapters concretos vivem em `app.adapters.outbound`. Esta release expõe
    apenas `get_home`; `get_extrato` será acrescentado em F4.
    """

    @abstractmethod
    def get_home(self, cpf: str) -> InvestorHome | None:
        """Retorna o snapshot Home do CPF ou `None` se não existir."""
