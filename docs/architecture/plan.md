# Plano de Arquitetura — Modernização da Jornada do Investidor

> **Status:** Aprovado
> **Última atualização:** 2026-05-04

Este documento consolida as decisões arquiteturais desta primeira release. Detalhes de cada escolha estão nos respectivos ADRs em [decisions/](decisions/).

---

## 1. Visão Geral

A solução substitui a CLI legada por uma arquitetura em três camadas:

```mermaid
flowchart LR
    subgraph Cliente
        Browser[Navegador - Portal Web]
    end
    subgraph Aplicacao
        Frontend[Frontend estatico\nHTML + JS + Chart.js]
        Backend[Backend FastAPI\nUvicorn :8000]
    end
    subgraph Dados
        Snapshot[(backend/data/{cpf}/home.json\nbackend/data/{cpf}/extrato.json\nsnapshot de homologacao)]
    end
    subgraph Legado
        CLI[CLI Python legada]
    end

    Browser -->|HTTP| Frontend
    Frontend -->|fetch /api| Backend
    Backend -->|porta InvestorRepository\nadapter JSON| Snapshot
    CLI -->|leitura on-demand| Snapshot
```

O backend segue **arquitetura hexagonal**: o domínio depende de uma porta `InvestorRepository`; o adapter desta release lê filesystem JSON; na release seguinte, um novo adapter consome os sistemas internos definitivos sem alterar domínio nem endpoints. As rotas FastAPI vivem diretamente em `backend/app/main.py` (volume baixo — 3 endpoints — não justifica subdividir em `adapters/inbound/`). Detalhes em [ADR 0002](decisions/0002-persistencia-dados.md).

---

## 2. Stack Resumida

| Camada | Tecnologia | Justificativa | ADR |
|--------|------------|---------------|-----|
| Backend | Python 3.11+ + FastAPI + Pydantic + Uvicorn | Continuidade com legado, OpenAPI nativo, validação automática | [0001](decisions/0001-stack-backend.md) |
| Persistência | Filesystem JSON via porta `InvestorRepository` (`backend/data/{cpf}/home.json`, `backend/data/{cpf}/extrato.json`) | Hexagonal: troca de fonte sem tocar domínio | [0002](decisions/0002-persistencia-dados.md) |
| Frontend | HTML + JS puro + Fetch API + Chart.js (CDN) | Custo operacional baixo, sem build, 2 telas | [0003](decisions/0003-stack-frontend.md) |
| Servidor estático | `python -m http.server 8080` | Zero dependência adicional em homologação | [0003](decisions/0003-stack-frontend.md) |

---

## 3. Estrutura do Repositório

```
LAB-Agents-SDD/
├── docs/
│   ├── 1-envisioning/
│   │   ├── modernizacao-jornada-investidor.md
│   │   └── TEMPLATE.md
│   ├── 2-kickoff/
│   │   └── modernizacao-jornada-investidor.md
│   ├── 3-features/
│   │   ├── f1-scaffolding-projeto/{spec.md, tasks.md}
│   │   ├── f2-login-mock/{spec.md, tasks.md}
│   │   ├── f3-consulta-home/{spec.md, tasks.md}
│   │   ├── f4-consulta-extrato/{spec.md, tasks.md}
│   │   └── TEMPLATE.md
│   └── architecture/                      # transversal (governa todas as features)
│       ├── plan.md
│       └── decisions/
│           ├── 0001-stack-backend.md
│           ├── 0002-persistencia-dados.md
│           ├── 0003-stack-frontend.md
│           ├── 0004-login-mockado.md
│           └── TEMPLATE.md
├── legacy/                                # aplicação CLI atualmente em produção
│   ├── legacy_app.py                      # entry point procedural
│   └── data/                              # snapshot de homologação (espelho do BD)
│       ├── 11111111111/{home.json, extrato.json}
│       ├── 22222222222/{home.json, extrato.json}
│       └── 33333333333/{home.json, extrato.json}
├── backend/                              # nova jornada (criada pelas features)
│   ├── app/
│   │   ├── main.py                       # FastAPI app + wiring/DI + rotas
│   │   ├── domain/                       # modelos Pydantic + portas (interfaces)
│   │   │   ├── models/
│   │   │   └── ports/
│   │   └── adapters/
│   │       └── outbound/                 # JsonInvestorRepository
│   ├── data/                             # cópia do snapshot legacy/data (feita em F1)
│   └── requirements.txt
└── frontend/                             # nova jornada (criada pelas features)
    ├── login.html                         # tela de login mock (F2)
    ├── index.html                         # tela Home (F3)
    ├── extrato.html                       # tela Extrato (F4)
    └── assets/{app.js, auth.js, login.js, styles.css}
```

> **`docs/architecture/UX/` é fonte de verdade visual.** É o handoff do time de design e tem três camadas determinísticas, da mais autoritativa para a menos:
>
> 1. **Tokens** — [`UX/tokens.md`](UX/tokens.md): cores, tipografia, spacing, raios. Token vence pixel.
> 2. **Componentes** — [`UX/components.md`](UX/components.md): catálogo de classes (`.card`, `.sidebar`, `.btn`, `.table`, `.badge`…). Use o que existe; registre antes de criar novo.
> 3. **Implementação** — [`UX/styles.css`](UX/styles.css): CSS canônico. F1 copia para `frontend/assets/styles.css`. **Telas não redeclaram cores, fontes ou espaçamentos.**
> 4. **Prints** — `*.png`: definem composição (que componentes em qual ordem) por tela; cada spec F2/F3/F4 lista os aplicáveis em *Referência Visual*.
>
> Veja o índice completo em [`UX/README.md`](UX/README.md).

---

## 4. Contratos da API

Base URL em homologação local: `http://localhost:8000/api`

### 4.1 `GET /api/health`

Verificação de disponibilidade.

**Response 200**:
```json
{ "status": "ok" }
```

### 4.2 `GET /api/home/{cpf}`

Retorna o resumo consolidado da Home para um CPF.

**Path params**:
- `cpf` (string, 11 dígitos numéricos)

**Response 200** (exemplo do perfil `11111111111` — investidor renda fixa):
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
    { "periodo": "2025-06", "rotuloGrafico": "JUN. 25", "rotuloLista": "Junho/25",     "valor": 215000.00 },
    { "periodo": "2025-07", "rotuloGrafico": "JUL. 25", "rotuloLista": "Julho/25",     "valor": 222000.00 },
    { "periodo": "2025-08", "rotuloGrafico": "AGO. 25", "rotuloLista": "Agosto/25",    "valor": 224500.00 },
    { "periodo": "2025-09", "rotuloGrafico": "SET. 25", "rotuloLista": "Setembro/25",  "valor": 230000.00 },
    { "periodo": "2025-10", "rotuloGrafico": "OUT. 25", "rotuloLista": "Outubro/25",   "valor": 233200.00 },
    { "periodo": "2025-11", "rotuloGrafico": "NOV. 25", "rotuloLista": "Novembro/25",  "valor": 236800.00 },
    { "periodo": "2025-12", "rotuloGrafico": "DEZ. 25", "rotuloLista": "Dezembro/25",  "valor": 239500.00 },
    { "periodo": "2026-01", "rotuloGrafico": "JAN. 26", "rotuloLista": "Janeiro/26",   "valor": 244000.00 },
    { "periodo": "2026-02", "rotuloGrafico": "FEV. 26", "rotuloLista": "Fevereiro/26", "valor": 242800.00 },
    { "periodo": "2026-03", "rotuloGrafico": "MAR. 26", "rotuloLista": "Março/26",     "valor": 246100.00 },
    { "periodo": "2026-04", "rotuloGrafico": "ABR. 26", "rotuloLista": "Abril/26",     "valor": 248020.00 },
    { "periodo": "2026-05", "rotuloGrafico": "MAI. 26", "rotuloLista": "Maio/26",      "valor": 250000.00 }
  ]
}
```

Campos:
- `referencia`: data de fechamento do snapshot (`YYYY-MM-DD`).
- `resumo.patrimonioTotal`: igual ao último `valor` da `evolucaoPatrimonial`.
- `resumo.crescimento30DiasValor`: diferença absoluta entre o último e o penúltimo mês da `evolucaoPatrimonial` (Mai/26 − Abr/26).
- `resumo.crescimento30DiasPercentual`: 2 casas decimais (ex.: `0.80` = 0,80%).
- `carteira`: lista de classes (Renda Fixa, Renda Variável); soma dos `percentual` é 100,00.
- `evolucaoPatrimonial`: 12 itens (Jun/25 a Mai/26) em ordem cronológica crescente; `periodo` em `YYYY-MM`. Cada item traz **dois rótulos pré-formatados** porque a UX usa formatos distintos: `rotuloGrafico` (compacto MAIÚSCULO, ex.: `MAI. 26`) é usado no eixo X do gráfico de linha; `rotuloLista` (extenso capitalizado, ex.: `Maio/26`) é usado no painel lateral de meses.

> **Princípio: snapshot pré-agregado.** Todos os totais, variações, percentuais e rótulos visíveis na UI nascem prontos no JSON. O backend serializa o snapshot; o frontend apenas formata moeda (BRL). Sem aritmética de domínio em nenhum dos lados.

**Response 404**: CPF não encontrado.
```json
{ "erro": "CPF não encontrado", "cpf": "99999999999" }
```

### 4.3 `GET /api/extrato/{cpf}`

Retorna a lista completa de movimentações de um CPF (todo o snapshot disponível para aquele CPF, sem filtro de período).

**Path params**:
- `cpf` (string, 11 dígitos numéricos)

**Query params**: — (nenhum nesta release)

**Response 200** (exemplo):
```json
{
  "cpf": "11111111111",
  "nome": "Helena Soares",
  "referencia": "2026-05-31",
  "movimentacoes": [
    {
      "data": "2026-04-28",
      "dataExtenso": "28 DE ABRIL DE 2026",
      "tipo": "Rendimento",
      "produto": "TESOURO IPCA+ 2032",
      "instituicao": "BANCO XPTO S.A.",
      "quantidade": 1,
      "precoUnitario": 318.50,
      "valorTotal": 318.50,
      "natureza": "ENTRADA"
    },
    {
      "data": "2026-04-22",
      "dataExtenso": "22 DE ABRIL DE 2026",
      "tipo": "APLICAÇÃO",
      "produto": "LCI BANCO ALFA - 22/04/2029",
      "instituicao": "BANCO ALFA S.A.",
      "quantidade": 1,
      "precoUnitario": 5000.00,
      "valorTotal": 5000.00,
      "natureza": "ENTRADA"
    }
  ]
}
```

Campos:
- `nome`/`referencia`: replicados do `home.json` apenas para servir como contexto da resposta (a UX da tela Extrato não exibe o nome — ver F4 spec).
- `data`: ISO `YYYY-MM-DD`; `dataExtenso`: pré-formatado em pt-BR no padrão MAIÚSCULO usado pelos cabeçalhos de grupo da UX (ex.: `28 DE ABRIL DE 2026`).
- `tipo`: rótulo livre exibido na coluna **Movimentação** (ex.: `Rendimento`, `APLICAÇÃO`, `RESGATE`, `COMPRA`, `VENDA`).
- `natureza`: enum `ENTRADA` | `SAIDA` — controla a cor do badge.
- `valorTotal`: sempre positivo; o sinal é dado por `natureza`.
- `quantidade`: numérico (inteiro ou decimal conforme o ativo).
- Lista ordenada por `data` decrescente.

> Filtro por período está fora do escopo desta release (ver F4 — Não-Escopo). A tela exibe o extrato completo do snapshot.

**Response 404**: CPF não encontrado.

### 4.4 Convenções

- Datas em ISO `YYYY-MM-DD`; mês em `YYYY-MM`.
- Valores monetários em BRL, decimal com ponto, sem símbolo de moeda.
- Percentuais em número decimal com 2 casas (ex.: `0.80`, `88.00`).
- `natureza` controla sinal/cor; `valorTotal` é sempre positivo.
- CORS habilitado para a origem do portal (`http://localhost:8080` em homologação).

Detalhes completos dos campos estão em [docs/1-envisioning/modernizacao-jornada-investidor.md](../1-envisioning/modernizacao-jornada-investidor.md) e nas specs de feature.

---

## 5. Perfis de Investidor (snapshot de homologação)

| CPF | Investidor | Perfil | Característica |
|-----|------------|--------|----------------|
| `11111111111` | Helena Soares | Renda fixa | ~88% em renda fixa, R$ 250k, evolução estável, proventos mensais |
| `22222222222` | Lucas Pereira | Balanceado | ~50% RF / ~50% RV, R$ 180k, movimentações mistas |
| `33333333333` | Camila Andrade | Renda variável | ~85% em renda variável, R$ 320k, crescimento 30d negativo (-0,99%) |

Valores numéricos consolidados em `data/<cpf>/home.json` e `data/<cpf>/extrato.json`.

---

## 6. Modelo de Erros

| Status | Quando | Body |
|--------|--------|------|
| 200 | Sucesso | Payload da feature |
| 404 | CPF não encontrado | `{ "erro": "CPF não encontrado", "cpf": "<cpf>" }` |
| 500 | Falha interna | `{ "erro": "Erro interno" }` |

---

## 7. Convenções de Implementação

Estas convenções são **vinculantes nesta release** e servem de fonte única para qualquer skill/agent que gerar código. Decorrem dos ADRs.

### 7.1 Backend — wiring e organização

- **Rotas vivem em `backend/app/main.py`.** Não criar `adapters/inbound/api/` nem `routers/`. Volume baixo (3 endpoints) não justifica subdivisão. ([ADR 0001](decisions/0001-stack-backend.md))
- **Modelos do domínio em pacote**, um arquivo por agregado: `backend/app/domain/models/<recurso>.py` (ex.: `home.py`, `extrato.py`). Pydantic v2 puro — sem `json`, `pathlib`, `os`, `fastapi` em `domain/`.
- **Adapter instanciado uma única vez** como variável de módulo em `main.py`:
  ```python
  repo = JsonInvestorRepository(base_dir=Path("backend/data"))
  ```
  Rotas usam `repo` diretamente — **sem `Depends()`** nesta release. (Razão: 3 endpoints, sem multi-tenancy nem swap em runtime.)
- **404 padronizado** via `JSONResponse`:
  ```python
  return JSONResponse(status_code=404, content={"erro": "CPF não encontrado", "cpf": cpf})
  ```
- **CORS** liberado apenas para `http://localhost:8080`, métodos `GET`.

### 7.2 Frontend — convenções

- `API_BASE = "http://localhost:8000/api"` (sufixo `/api` incluso).
- Toda página HTML carrega scripts com `<script type="module">` — `auth.js` exporta funções ES; sem `type="module"` o `import` quebra com `SyntaxError`.
- Servidor estático: `python -m http.server 8080` na raiz `frontend/`. Acesso obrigatório via `http://localhost:8080/...`, nunca `file://`.
- Sessão mock em `sessionStorage` (`auth.js`); guard `requireAuth()` antes de qualquer chamada de API em páginas autenticadas. ([ADR 0004](decisions/0004-login-mockado.md))

---

## 8. Decisões Arquiteturais Registradas

- [ADR 0001 — Stack do Backend](decisions/0001-stack-backend.md)
- [ADR 0002 — Persistência de Dados](decisions/0002-persistencia-dados.md)
- [ADR 0003 — Stack do Frontend](decisions/0003-stack-frontend.md)
- [ADR 0004 — Login Mockado](decisions/0004-login-mockado.md)

---

## 9. Próximas Releases (fora do escopo desta)

- Substituição do snapshot de homologação por integração com sistemas internos definitivos.
- Autenticação/autorização do investidor (B2C).
- Paginação e exportação no extrato.
- Deploy em ambiente produtivo com observabilidade integrada.
