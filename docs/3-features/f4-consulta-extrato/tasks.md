# Tasks: Consulta Extrato do Investidor

**Feature**: `f4-consulta-extrato`
**Spec**: [spec.md](spec.md)
**Depende de**: [`f3-consulta-home`](../f3-consulta-home/spec.md) (porta `InvestorRepository` e adapter já criados; sidebar shell), [`f2-login-mock`](../f2-login-mock/spec.md) (sessão e botão Sair) e [`f1-scaffolding-projeto`](../f1-scaffolding-projeto/spec.md)
**ADRs**: [0001](../../architecture/decisions/0001-stack-backend.md), [0002](../../architecture/decisions/0002-persistencia-dados.md), [0003](../../architecture/decisions/0003-stack-frontend.md), [0004](../../architecture/decisions/0004-login-mockado.md)

> Marque `[P]` em tarefas que podem ser feitas em paralelo (independentes entre si).

## Fase: Backend — Endpoint `GET /api/extrato/{cpf}`

- [ ] Criar `backend/app/domain/models/extrato.py` com modelos Pydantic: `MovimentacaoExtrato` (incluindo `dataExtenso`), `ExtratoResponse` (com `cpf`, `nome`, `referencia`, `movimentacoes`)
- [ ] **Estender** a porta `InvestorRepository` (criada em F3 com apenas `get_home`) acrescentando o método abstrato `get_extrato(cpf: str) -> ExtratoResponse | None`
- [ ] **Estender** o adapter `JsonInvestorRepository` implementando `get_extrato`: lê `backend/data/<cpf>/extrato.json`, mapeia para os modelos do domínio (sem filtro de período) e retorna `None` quando o arquivo não existir
- [ ] Implementar rota `GET /api/extrato/{cpf}` em `backend/app/main.py` (mesmo padrão da rota de Home):
    - [ ] Chamar `repo.get_extrato(cpf)` (mesma instância `repo` já criada em F3)
    - [ ] Se `None`, retornar `JSONResponse(status_code=404, content={"erro": "CPF não encontrado", "cpf": cpf})` (CA-F-003)
    - [ ] Caso contrário, retornar o modelo `ExtratoResponse` com `movimentacoes` ordenadas por `data` **descendente**
    - [ ] Quando o snapshot existe mas não tem movimentações, retornar `200` com `movimentacoes: []` (CA-F-002)
- [ ] [P] Validar manualmente via Swagger os casos CA-F-001 a CA-F-003

## Fase: Frontend — Tela Extrato

- [ ] Estender `frontend/extrato.html` (esqueleto de F1, sidebar/Sair de F2) com: título **Extratos**, área de mensagem (loading/erro/vazio) e container da lista agrupada — **sem** inputs de data, botão **Filtrar**, botão **Voltar para Home** inline e **sem** indicação do nome do investidor logado. Confirmar que o `<script type="module" src="assets/app.js" defer>` e o `data-page="extrato"` já estão presentes desde F1/F2.
- [ ] Verificar que [`UX/components.md`](../../architecture/UX/components.md) já cobre `.table`, `.badge--entrada` e `.badge--saida`. CSS local da feature **apenas** para o cabeçalho de agrupamento por data, via `var(--token)` de [`UX/tokens.md`](../../architecture/UX/tokens.md). Componente novo? Registre primeiro em `UX/components.md` + `UX/styles.css` (e re-copie para `frontend/assets/styles.css`). Não redeclarar cores/fontes/spacing.
- [ ] Estender `frontend/assets/app.js` com a lógica do Extrato (mesmo módulo da Home; `requireAuth`/`getCpf`/`clearCpf` já importados em F2):
    - [ ] Bootstrap **apenas quando** `document.body.dataset.page === 'extrato'` (mesma convenção usada em F2/F3)
    - [ ] Chamar `requireAuth()` antes de qualquer chamada de API (RF-008 / CA-F-008) — já deve estar em F2; apenas garantir
    - [ ] Ler CPF via `getCpf()` (sem querystring; sem input)
    - [ ] No load: chamar `fetch(`${API_BASE}/extrato/${cpf}`)` e renderizar
    - [ ] Renderização agrupada por `dataExtenso` (já vem `D DE MES DE AAAA` em maiúsculas), ordem decrescente preservada do backend (RF-005 / CA-F-004) — sem função `formatDataBR` no front
    - [ ] Colunas exatas: Movimentação, Produto, Instituição, Quantidade, Preço Unitário, Valor Total + badge de natureza (RF-006)
    - [ ] Renderização do badge de natureza (RF-007 / CA-F-005)
    - [ ] Tratamento de lista vazia (RF-003 / CA-F-007)
    - [ ] Tratamento de `404` (CPF inexistente) com mensagem amigável
    - [ ] Item **Início** da sidebar navega para `index.html` (RF-010 / CA-F-010) — já implementado em F2
    - [ ] Botão **Sair** chama `clearCpf()` + redireciona para `login.html` (RF-009 / CA-F-009) — já implementado em F2

## Fase: Validação contra a Spec

- [ ] Rodar cenários CA-F-001 a CA-F-010 conforme [spec.md → Critérios de Aceite](spec.md#critérios-de-aceite-obrigatório)
- [ ] Validar checklist Não-funcional/Qualidade da spec (tempo < 1s, colunas presentes, 3 perfis distintos via Sair+login, Swagger gerado)

## Fase: Critérios de Aceite

- [ ] Validar checklist completo de [Critérios de Aceite da feature](spec.md#critérios-de-aceite-obrigatório) (Funcional + Não-funcional + Processo/Arquitetura).
