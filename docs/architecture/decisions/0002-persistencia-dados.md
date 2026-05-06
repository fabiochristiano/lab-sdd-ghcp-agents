# Persistência de Dados e Arquitetura Hexagonal

**Status**: Aceito  
**Data**: 2026-05-04

## Contexto

Esta primeira release da modernização da jornada do investidor consome um **snapshot curado de dados de homologação** com 3 perfis representativos, fornecido pelo time de produto. A integração com os sistemas internos definitivos (que será a fonte oficial dos dados) está fora do escopo desta release e será tratada em uma release subsequente.

A escolha de persistência precisa, portanto, atender duas pressões aparentemente opostas:

- **Curto prazo**: zero dependência de infraestrutura, dados estáticos, baixo volume, leitura apenas, formato legível em revisão.
- **Médio prazo**: trocar a fonte (snapshot → APIs internas / banco gerenciado) sem reabrir domínio nem endpoints.

A forma de conciliar as duas pressões é desacoplar o **acesso a dados** do **domínio** por meio de uma porta (interface) — abordagem central da **arquitetura hexagonal (ports & adapters)**. Esta ADR cobre, portanto, duas decisões correlatas:

1. **Como o backend conversa com a fonte de dados** (porta de saída).
2. **Qual adapter usaremos nesta release** (filesystem JSON).

## Prioridades e Requisitos (ordenados)

1. **Substituibilidade da fonte de dados** — Trocar snapshot JSON por API/banco real na próxima release não pode tocar domínio nem endpoints.
2. **Domínio independente de I/O** — A regra de negócio (cálculos, agregações futuras) não deve importar nada de filesystem, HTTP ou ORM.
3. **Zero dependência de infraestrutura externa nesta release** — Roda em homologação local/VM interna.
4. **Legibilidade humana** — O time de produto e o time técnico revisam os dados em PR.
5. **Reuso entre legado e novo backend** — A CLI legada (mantida durante a transição) e a nova API consomem a mesma fonte para garantir paridade.
6. **Granularidade alinhada aos endpoints** — A camada de dados deve refletir a forma como a aplicação consulta (Home e Extrato são casos de uso distintos).

## Arquitetura Hexagonal (ports & adapters)

### Diagrama

```mermaid
flowchart LR
    subgraph Externo[Mundo externo]
        HTTP[HTTP - FastAPI]
        FS[(Filesystem JSON\nbackend/data/{cpf}/home.json\nbackend/data/{cpf}/extrato.json)]
        FuturaAPI[(Sistemas internos definitivos\nrelease futura)]
    end

    subgraph Hex[Backend - hex]
        direction LR
        AdapterIn[Adapter de entrada\nrouters FastAPI] --> Domain
        Domain[Dominio\nuse cases + modelos] --> Port[Porta de saida\nInvestorRepository]
        Port -.implementado por.-> AdapterFS[Adapter JSON]
        Port -.no futuro.-> AdapterAPI[Adapter sistemas internos]
    end

    HTTP --> AdapterIn
    AdapterFS --> FS
    AdapterAPI -.-> FuturaAPI
```

### Porta (interface)

A porta cresce **incrementalmente** entre features: a F3 declara apenas `get_home`; a F4 acrescenta `get_extrato`. Forma final ao fim do épico:

```python
# backend/app/domain/ports/investor_repository.py
from abc import ABC, abstractmethod
from app.domain.models.home import InvestorHome
from app.domain.models.extrato import ExtratoResponse

class InvestorRepository(ABC):
    @abstractmethod
    def get_home(self, cpf: str) -> InvestorHome | None: ...

    @abstractmethod
    def get_extrato(self, cpf: str) -> ExtratoResponse | None: ...
```

### Adapter desta release

`JsonInvestorRepository` lê o filesystem, mapeia para os modelos do domínio e devolve. Não vaza `dict`, `Path` ou outras primitivas de I/O para fora.

### Adapter da próxima release

`ApiInvestorRepository` (ou nome equivalente) implementa a mesma porta consumindo APIs/SDK internos. **Domínio e endpoints não mudam.**

### Wiring

O adapter é instanciado **uma única vez** em `backend/app/main.py` como variável de módulo (ex.: `repo = JsonInvestorRepository(...)`) e as rotas o consomem diretamente — sem `Depends()` nesta release (escopo pequeno, um único adapter, sem swap em runtime). Caso uma release futura precise de overrides em testes ou múltiplas implementações, migrar para `Depends(get_repository)`.

## Layout dos Dados (adapter JSON)

**Um arquivo `home.json` e um `extrato.json` por CPF**, em diretório nomeado pelo CPF (em `backend/data/<cpf>/`):

```
backend/data/
├── 11111111111/
│   ├── home.json
│   └── extrato.json
├── 22222222222/
│   ├── home.json
│   └── extrato.json
└── 33333333333/
    ├── home.json
    └── extrato.json
```

Justificativas:

- **Granularidade dos casos de uso**: Home e Extrato são endpoints distintos, com modelos distintos, com cadências de atualização distintas. Espelhar essa separação no armazenamento mantém a coerência conceitual.
- **Leitura mínima por requisição**: cada chamada lê só o arquivo que importa.
- **Diff de PR mais nítido**: alterar o extrato de um CPF muda 1 arquivo pequeno, não um arquivo grande consolidado.
- **Aderência ao adapter futuro**: APIs internas tipicamente expõem endpoints separados para resumo e movimentações; a estrutura local já antecipa essa forma.

### Esquema dos arquivos (resumido)

`backend/data/<cpf>/home.json`:

```json
{
  "cpf": "11111111111",
  "nome": "Helena Soares",
  "referencia": "2026-05-31",
  "resumo": {
    "patrimonioTotal": 250000.00,
    "crescimento30DiasValor": 1980.00,
    "crescimento30DiasPercentual": 0.80,
    "proventos90Dias": 1350.00
  },
  "carteira": [
    { "classe": "Renda Fixa",     "valor": 220000.00, "percentual": 88.00 },
    { "classe": "Renda Variável", "valor":  30000.00, "percentual": 12.00 }
  ],
  "evolucaoPatrimonial": [
    { "periodo": "2026-05", "rotuloGrafico": "MAI. 26", "rotuloLista": "Maio/26", "valor": 250000.00 }
  ]
}
```

`backend/data/<cpf>/extrato.json`:

```json
{
  "cpf": "11111111111",
  "nome": "Helena Soares",
  "referencia": "2026-05-31",
  "movimentacoes": [
    {
      "data": "2026-04-23",
      "dataExtenso": "23 DE ABRIL DE 2026",
      "tipo": "Rendimento",
      "produto": "TESOURO IPCA+ 2032",
      "instituicao": "TESOURO DIRETO",
      "quantidade": 1,
      "precoUnitario": 450.00,
      "valorTotal": 450.00,
      "natureza": "ENTRADA"
    }
  ]
}
```

## Princípio: snapshot pré-agregado

Como o foco do laboratório é o **workflow de agents + SDD** (e não lógica de domínio financeiro), o snapshot é modelado de forma que **toda informação visível na UI nasce pronta no JSON**:

- Totais, variações, percentuais e rótulos formatados (ex.: `MAI. 26` para o eixo do gráfico, `Maio/26` para o painel lateral, `28 DE ABRIL DE 2026` para cabeçalhos de grupo do extrato) são pré-calculados e gravados nos arquivos.
- O **backend** age como adapter puro: lê o JSON, mapeia para os modelos Pydantic e serializa. **Não soma, não agrupa, não calcula variações.**
- O **frontend** apenas renderiza. Única transformação aceita: formatação de moeda BRL via `Intl.NumberFormat`. Datas e rótulos de gráfico vêm prontos do backend.
- A coerência entre campos derivados (ex.: `resumo.patrimonioTotal` igual ao último `evolucaoPatrimonial[].valor`; `resumo.crescimento30DiasValor` igual à diferença entre os dois últimos meses) é garantida no momento da curação do snapshot, não em runtime.

Quando o adapter futuro (sistemas internos definitivos) substituir o snapshot JSON, ele assume a mesma responsabilidade: devolver dados já agregados no formato esperado pelos modelos do domínio. Eventual lógica de agregação passa a viver na origem (ETL/SDK), mantendo domínio e UI inalterados.

## Opções consideradas (adapter)

### Opção 1: Filesystem JSON com 1 home + 1 extrato por CPF (escolhida)

- **Substituibilidade**: ✅ encapsulado pela porta `InvestorRepository`.
- **Domínio independente de I/O**: ✅
- **Zero dependência**: ✅ nativo em Python (`json`).
- **Legibilidade**: ✅
- **Reuso legado/novo**: ✅ (CLI usa o mesmo adapter ou um leitor equivalente).
- **Granularidade alinhada**: ✅ um arquivo por caso de uso.

### Opção 2: Filesystem JSON único consolidado (`data/investors.json`)

- **Substituibilidade**: ✅
- **Domínio independente de I/O**: ✅
- **Zero dependência**: ✅
- **Legibilidade**: ⚠️ revisar uma alteração pontual no extrato exige abrir um arquivo grande.
- **Granularidade alinhada**: ❌ mistura os dois casos de uso num só agregado.

### Opção 3: SQLite

- **Substituibilidade**: ✅ (atrás da porta).
- **Domínio independente de I/O**: ✅
- **Zero dependência**: ⚠️ exige seed e schema.
- **Legibilidade**: ❌ precisa de cliente SQL.
- **Granularidade**: depende do schema; volume de 3 perfis não justifica.

### Opção 4: Banco gerenciado (Cosmos DB / Postgres)

- **Substituibilidade**: ✅ (atrás da porta).
- **Zero dependência**: ❌ exige conta, conexão, secrets.
- **Volume**: ❌ overkill para 3 perfis estáticos de homologação.
- **Substituibilidade futura efetiva**: ⚠️ fixaria a release num provedor que provavelmente não é o destino final dos dados.

## Decisão

1. **Adotar arquitetura hexagonal** no backend: domínio depende de uma porta `InvestorRepository`; endpoints e adapters dependem do domínio, nunca o contrário.
2. **Adapter desta release**: `JsonInvestorRepository`, lendo `backend/data/<cpf>/home.json` e `backend/data/<cpf>/extrato.json` (snapshot copiado de `legacy/data/` em F1).
3. **Adapter da próxima release**: nova classe que implementa a mesma porta, consumindo os sistemas internos definitivos. Domínio e endpoints permanecem intactos.

Esta combinação atende todas as prioridades e justifica iniciar com JSON sem comprometer a evolução.

## Notas de Implementação

- Os arquivos JSON podem ser carregados sob demanda em cada chamada (volume baixo, sem hot path crítico) ou mantidos em cache em memória — decisão local do adapter, transparente para o domínio.
- O adapter é responsável por:
  - Mapear JSON → modelos do domínio (Pydantic).
  - Retornar `None` quando o CPF não existe (404 é decidido na borda HTTP).
  - Devolver os dados no formato esperado pelos modelos do domínio, sem agregar/calcular nada (princípio do snapshot pré-agregado).
- A CLI legada pode usar o mesmo adapter ou um leitor equivalente; em qualquer caso, a fonte é a mesma.
- Estrutura de pastas no backend (rotas em `main.py`, sem `adapters/inbound/` nesta release — ver [plan.md §7.1](../plan.md)):
  ```
  backend/app/
  ├── domain/
  │   ├── models/
  │   │   ├── home.py
  │   │   └── extrato.py
  │   └── ports/
  │       └── investor_repository.py
  ├── adapters/
  │   └── outbound/
  │       └── json_investor_repository.py
  └── main.py                      # FastAPI app + CORS + wiring + rotas
  ```

## Referências

- Alistair Cockburn, *Hexagonal Architecture* — https://alistair.cockburn.us/hexagonal-architecture/
- [Plano de arquitetura](../plan.md)
