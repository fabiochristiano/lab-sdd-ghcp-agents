# Tasks: Consulta Home do Investidor

**Feature**: `f3-consulta-home`
**Spec**: [spec.md](spec.md)
**Depende de**: [`f1-scaffolding-projeto`](../f1-scaffolding-projeto/spec.md) (esqueleto backend/frontend, `/api/health`, `auth.js`) e [`f2-login-mock`](../f2-login-mock/spec.md) (sessão com CPF disponível e botão Sair padronizado)
**ADRs**: [0001](../../architecture/decisions/0001-stack-backend.md), [0002](../../architecture/decisions/0002-persistencia-dados.md), [0003](../../architecture/decisions/0003-stack-frontend.md), [0004](../../architecture/decisions/0004-login-mockado.md)

> Marque `[P]` em tarefas que podem ser feitas em paralelo (independentes entre si).
> O scaffolding (`backend/`, `frontend/`, `requirements.txt`, CORS, `API_BASE`, Chart.js, `auth.js`) **já está pronto** em F1, e o login mock + guards/Sair estão em F2 — esta feature foca em domínio e UI de Home.

## Fase: Backend — Endpoint `GET /api/home/{cpf}`

- [ ] Criar `backend/app/domain/models/home.py` com modelos Pydantic: `ResumoPatrimonial` (`patrimonioTotal`, `crescimento30DiasValor`, `crescimento30DiasPercentual`, `proventos90Dias`), `CarteiraClasse`, `EvolucaoPatrimonialItem` (com `periodo`, `rotuloGrafico`, `rotuloLista`, `valor`), `InvestorHome` (espelhando contrato do plan.md)
- [ ] Criar `backend/app/domain/ports/investor_repository.py` com a interface `InvestorRepository` declarando **apenas** o método abstrato `get_home(cpf: str) -> InvestorHome | None` conforme [ADR 0002](../../architecture/decisions/0002-persistencia-dados.md). O método `get_extrato` será acrescentado em F4.
- [ ] Criar `backend/app/adapters/outbound/json_investor_repository.py` implementando `InvestorRepository.get_home` lendo `backend/data/<cpf>/home.json` (e mapeando para os modelos do domínio); retornar `None` quando o arquivo não existir
- [ ] Em `backend/app/main.py`: instanciar **uma vez** `repo = JsonInvestorRepository(...)` no módulo (sem `Depends()` nesta release) e implementar a rota `GET /api/home/{cpf}`:
    - [ ] Chamar `repo.get_home(cpf)`
    - [ ] Se `None`, retornar `JSONResponse(status_code=404, content={"erro": "CPF não encontrado", "cpf": cpf})`
    - [ ] Caso contrário, retornar o modelo Pydantic (FastAPI serializa)
- [ ] [P] Validar manualmente via Swagger (`http://localhost:8000/docs`) os casos CA-F-001, CA-F-002, CA-F-003 da spec

## Fase: Frontend — Tela Home

- [ ] Estender `frontend/index.html` (esqueleto criado em F1, sidebar/Sair adicionados em F2) com: banner duplo (crescimento de patrimônio em 30 dias + proventos em 90 dias) com card de **Patrimônio total** ao lado, card **Minha Carteira** (donut + tabela classe/valor/percentual), container do gráfico **Evolução Patrimonial** com painel lateral listando meses
    - [ ] **Não** incluir card **Proventos** separado (proventos aparecem apenas como segunda frase do banner duplo, lendo `resumo.proventos90Dias`)
    - [ ] **Não** incluir input de CPF, botão **Consultar**, nem botão **Ver Extrato** inline — Home carrega automaticamente o CPF da sessão; navegação para Extrato é feita pela sidebar (item **Extratos**)
    - [ ] Confirmar que o `<script type="module" src="assets/app.js" defer>` já está presente desde F1 — esta feature NÃO troca o script tag
- [ ] CSS local da Home **apenas** para layout não coberto pelo catálogo (ex.: posicionamento do banner duplo, grid do donut+legenda, painel lateral de meses). Toda cor/fonte/espaçamento via `var(--token)` de [`UX/tokens.md`](../../architecture/UX/tokens.md). Componente novo? Registre em [`UX/components.md`](../../architecture/UX/components.md) + `UX/styles.css` antes (e re-copie para `frontend/assets/styles.css`).
- [ ] Estender `frontend/assets/app.js` com lógica da Home (já é módulo ES; `requireAuth`/`getCpf`/`clearCpf` já importados em F2):
    - [ ] Chamar `requireAuth()` antes de qualquer chamada de API (RF-009 / CA-F-004) — já deve estar em F2; apenas garantir
    - [ ] Ler CPF via `getCpf()` (RF-003)
    - [ ] Função `formatBRL(valor)` e `formatPercent(valor)` (RF-004, RF-005) — únicas transformações permitidas no front (RF-012)
    - [ ] Bootstrap automático **apenas quando** `document.body.dataset.page === 'home'` (ou convenção equivalente definida em F2): mostra loading → chama `GET ${API_BASE}/home/${cpf}` → renderiza blocos OU mensagem de erro
    - [ ] Renderização de cada bloco lendo direto do JSON, sem somar/calcular: banner duplo (frase 1 com `crescimento30Dias*`, frase 2 com `proventos90Dias`); card patrimônio total via `patrimonioTotal`; card carteira com donut sobre `carteira[]` (legenda usa `classe`, `valor` e `percentual`); gráfico Chart.js sobre `evolucaoPatrimonial[]` usando `rotuloGrafico` como label do eixo X; painel lateral via `evolucaoPatrimonial[]` invertido usando `rotuloLista`
- [ ] [P] Tratar caso `404` (RF-008) e caso de backend offline com mensagens distintas

## Fase: Validação contra a Spec

- [ ] Rodar cenários CA-F-001 a CA-F-009 manualmente conforme [spec.md → Critérios de Aceite](spec.md#critérios-de-aceite-obrigatório)
- [ ] Validar checklist Não-funcional/Qualidade da spec (tempo < 1s, todos campos exibidos, 3 perfis distintos via Sair+login, Swagger gerado)

## Fase: Critérios de Aceite

- [ ] Validar checklist completo de [Critérios de Aceite da feature](spec.md#critérios-de-aceite-obrigatório) (Funcional + Não-funcional + Processo/Arquitetura).
