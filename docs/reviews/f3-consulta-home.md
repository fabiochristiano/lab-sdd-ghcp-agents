# Revisão — feature `f3-consulta-home`

> Data: 2026-05-06 · Revisor: sdd-reviewer

🎯 Alvo
- `backend/app/main.py`
- `backend/app/domain/models/home.py`
- `backend/app/domain/ports/investor_repository.py`
- `backend/app/adapters/outbound/json_investor_repository.py`
- `frontend/index.html` (não modificado nesta feature; herdado de F2)
- `frontend/assets/app.js`
- `frontend/assets/styles.css` (seção "Home — layout local (F3)")
- `docs/3-features/f3-consulta-home/tasks.md` (status das fases)

📚 Fontes
- Spec: `docs/3-features/f3-consulta-home/spec.md` (RF-001..RF-012, CA-F-001..CA-F-009)
- Tasks: `docs/3-features/f3-consulta-home/tasks.md`
- Plan: `docs/architecture/plan.md` §3 (estrutura), §4.2 (contrato `GET /api/home/{cpf}`), §6 (erros), §7.1 (wiring backend), §7.2 (frontend)
- ADRs: 0001 (FastAPI/Pydantic), 0002 (porta `InvestorRepository` cresce incremental — só `get_home` em F3), 0003 (HTML+JS+Chart.js CDN), 0004 (login mock, sessão `sessionStorage`)
- UX: `UX/tokens.md`, `UX/components.md`, `UX/styles.css`, prints `home-*.png`

✅ Conformidade

**Backend**
- `domain/models/home.py` espelha exatamente o contrato do plan §4.2 (`ResumoPatrimonial`, `CarteiraClasse`, `EvolucaoPatrimonialItem` com `periodo`/`rotuloGrafico`/`rotuloLista`/`valor`, `InvestorHome`).
- `domain/ports/investor_repository.py` declara **apenas** `get_home` (ADR 0002 — crescimento incremental; `get_extrato` fica para F4).
- `domain/` sem imports de `fastapi`, `json`, `pathlib` ou filesystem (plan §7.1).
- `JsonInvestorRepository.get_home` retorna `None` quando arquivo ausente; mapeia via `InvestorHome.model_validate` (não vaza `dict`/`Path` — ADR 0002).
- `main.py`: instância única `repo = JsonInvestorRepository(...)` como variável de módulo, sem `Depends()` (plan §7.1).
- Rota `GET /api/home/{cpf}`: 200 com modelo Pydantic; 404 via `JSONResponse(status_code=404, content={"erro": "CPF não encontrado", "cpf": cpf})` — bate exatamente com plan §4.2 e §6 (RF-002).
- CORS preservado para `http://localhost:8080`, métodos `GET` (plan §7.1).

**Frontend**
- `index.html` intocado nesta feature — sidebar, Sair e `<script type="module" src="assets/app.js" defer>` herdados de F1/F2 conforme tasks.md ("esta feature NÃO troca o script tag").
- `app.js`: `requireAuth()` antes de qualquer fetch (RF-009/CA-F-004); CPF via `getCpf()` (RF-003); bootstrap apenas quando `data-page === 'home'`.
- `formatBRL` via `Intl.NumberFormat('pt-BR', currency: 'BRL')` produz `R$ 187.450,32` (RF-004/CA-F-006); `formatPercent` com 2 casas e vírgula (RF-005/CA-F-007).
- Loading "Carregando..." antes do fetch (RF-006); 404 → "CPF não encontrado" (RF-008); falha de rede → "Erro ao consultar. Verifique se o backend está em execução." (caso extremo do spec).
- Renderização sem agregação (RF-012): banner duplo lê direto `crescimento30Dias*` e `proventos90Dias`; card patrimônio total via `patrimonioTotal`; carteira itera `carteira[]`; gráfico usa `rotuloGrafico` no eixo X em ordem crescente; painel lateral usa `rotuloLista` com `[...].reverse()` (RF-007).
- Sem card "Proventos" separado, sem input de CPF, sem botão "Ver Extrato" inline (tasks.md "Não incluir...").
- Cores Chart.js via `getComputedStyle('--color-primary' / '--color-primary-2')`; sem hex hardcoded em JS (spec §"Design system").
- CSS local restrito a grids/layout (`.home-topo`, `.home-carteira`, `.home-evolucao`, `.home-evolucao__lista`) usando apenas `var(--token)`. Componentes do catálogo (`.card`, `.card--total`, `.card--banner-primary`, `.table`, `.muted`, `.text-right`) reutilizados sem redeclarar cores/fontes/spacing.

⚠️ Divergências

1. **[ALTO][FALTA] Validação de formato do path-param `cpf` em `backend/app/main.py:28-35` e `backend/app/adapters/outbound/json_investor_repository.py:14-15`.**
   - Esperado: plan.md §4.2 declara `cpf (string, 11 dígitos numéricos)` como contrato. Sem validação no boundary, a rota aceita qualquer string e a concatena em `self._base_dir / cpf / "home.json"`, expondo a aplicação a **path traversal** (ex.: `cpf=..%2F..%2Fetc` resolve fora de `backend/data/`). Atualmente cai num `is_file() == False` e retorna 404, mas o ataque é viável contra arquivos `home.json` em diretórios irmãos arbitrários.
   - Encontrado: `cpf: str` sem validação; `Path` recebe input bruto.
   - Fonte: plan §4.2 (formato declarado) + checklist Q&S (path traversal em filesystem-backed adapters).
   - Ação: validar no boundary (`if not (cpf.isdigit() and len(cpf) == 11): return JSONResponse(status_code=404, content={"erro": "CPF não encontrado", "cpf": cpf})`) antes de chamar o repo. Mantém o contrato 404 do plan e elimina o vetor.

2. **[BAIXO][DIVERGÊNCIA] `base_dir` em `backend/app/main.py:20` diverge do snippet prescritivo do plan §7.1.**
   - Esperado: plan §7.1 mostra `repo = JsonInvestorRepository(base_dir=Path("backend/data"))` (caminho relativo a partir da raiz do repo).
   - Encontrado: `Path(__file__).resolve().parent.parent / "data"` (caminho absoluto via `__file__`).
   - Fonte: plan §7.1.
   - Justificativa do desvio: o lab-guide 01-scaffolding instrui `cd backend && uvicorn app.main:app`, com isso `Path("backend/data")` resolveria para `backend/backend/data` e quebraria. O desvio é robusto a CWD e funcionalmente correto.
   - Ação: aceitar como pragmático **ou** atualizar o snippet do plan §7.1 para refletir a forma robusta. Pela régua do lab (`BAIXO` = ignorar), pode ficar como está — mas vale registrar para que o plan deixe de divergir do código.

🔒 Q&S
- **XSS via `innerHTML`** em `app.js:80-138`: campos do payload (`classe`, `rotuloLista`, `rotuloGrafico`) são interpolados em template strings. Nesta release, a fonte é o snapshot JSON controlado em `backend/data/`, então o risco é teórico. Anotação para a release que substituir o adapter JSON por sistemas internos definitivos (ADR 0002): trocar para `textContent` ou escape, ou aceitar o risco com nota explícita. Não bloqueia F3.
- **Path traversal**: coberto na divergência 1.
- **CORS**: restrito a `http://localhost:8080`/GET. OK.
- **Stacktrace/erro vazado**: rota não captura exceção do `model_validate` — payload corrompido cairia em 500 default do FastAPI sem body customizado. Plan §6 prescreve `{"erro": "Erro interno"}` para 500. Não exigido por nenhuma RF/CA-F desta feature; fica como dívida de plataforma (não atribuir a F3).

📋 Veredito: **Aprovado com ressalvas** — item 1 (ALTO, path traversal) deve ser corrigido pela régua do lab; item 2 (BAIXO) pode ser ignorado.
