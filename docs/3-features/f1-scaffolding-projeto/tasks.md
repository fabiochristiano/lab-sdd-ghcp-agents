# Tasks: Scaffolding do Projeto

**Feature**: `f1-scaffolding-projeto`  
**Spec**: [spec.md](spec.md)  
**ADRs**: [0001](../../architecture/decisions/0001-stack-backend.md), [0002](../../architecture/decisions/0002-persistencia-dados.md), [0003](../../architecture/decisions/0003-stack-frontend.md), [0004](../../architecture/decisions/0004-login-mockado.md)

> Marque `[P]` em tarefas que podem ser feitas em paralelo (independentes entre si).

## Fase: Backend — esqueleto + healthcheck

- [ ] Criar `backend/requirements.txt` com `fastapi`, `uvicorn[standard]`, `pydantic` (v2)
- [ ] Criar estrutura de diretórios conforme [plan.md §3](../../architecture/plan.md):
    - `backend/app/__init__.py`
    - `backend/app/main.py`
    - `backend/app/domain/__init__.py`
    - `backend/app/domain/models/__init__.py`
    - `backend/app/domain/ports/__init__.py`
    - `backend/app/adapters/__init__.py`
    - `backend/app/adapters/outbound/__init__.py`
- [ ] Em `backend/app/main.py`: criar instância `FastAPI`, habilitar `CORSMiddleware` para `http://localhost:8080` (apenas `GET`), expor `GET /api/health` retornando `{"status": "ok"}`
- [ ] [P] Validar manualmente:
    - `pip install -r backend/requirements.txt` em venv limpo (CA-F-006)
    - `uvicorn app.main:app --reload --port 8000` sobe sem erro
    - `curl http://localhost:8000/api/health` → `200 {"status":"ok"}` (CA-F-001)
    - Swagger em `http://localhost:8000/docs` lista `/api/health` (CA-F-002)

## Fase: Snapshot de dados

- [ ] Copiar `legacy/data/` (snapshot de homologação que espelha o banco usado pela aplicação legada) para `backend/data/`, preservando a estrutura `<cpf>/{home.json,extrato.json}` (CA-F-007, RF-006)
    - Exemplo (PowerShell, da raiz): `Copy-Item -Recurse legacy\data backend\data`
- [ ] Conferir que `backend/data/11111111111/home.json`, `.../22222222222/...`, `.../33333333333/...` existem com `home.json` e `extrato.json` em cada
- [ ] Validar que o conteúdo é idêntico ao de `legacy/data/<cpf>/...` (cópia, não link)

## Fase: Frontend — esqueleto + assets

- [ ] [P] Criar `frontend/index.html` com estrutura HTML mínima:
    - `<head>` com `<meta charset>`, viewport, `<link rel="stylesheet" href="assets/styles.css">`, `<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>`
    - `<script type="module" src="assets/app.js" defer></script>` — **`type="module"` é obrigatório** porque `app.js` consome `auth.js` via `import` (F2/F3); sem isso o navegador joga `SyntaxError`
    - `<body>` com cabeçalho e um `<main>` vazio
- [ ] [P] Criar `frontend/extrato.html` espelhando o `<head>` de `index.html` (mesmo `<script type="module">` apontando para `assets/app.js`); `<body>` com cabeçalho e `<main>` vazio
- [ ] [P] Criar `frontend/login.html` esqueleto mínimo: `<head>` com viewport+CSS; `<body><main></main></body>`. **NÃO** incluir `<script>` de `login.js` aqui — F2 substitui este esqueleto pelo `login.html` completo (com form, título e `<script type="module" src="assets/login.js">`)
- [ ] [P] Copiar [`docs/architecture/UX/styles.css`](../../architecture/UX/styles.css) para `frontend/assets/styles.css` **sem alterações** — é a implementação canônica dos design tokens ([`UX/tokens.md`](../../architecture/UX/tokens.md)) e componentes ([`UX/components.md`](../../architecture/UX/components.md)). F2/F3/F4 só consomem as classes; nenhuma feature redeclara cores, fontes ou espaçamentos.
    - Exemplo (PowerShell, da raiz): `Copy-Item docs\architecture\UX\styles.css frontend\assets\styles.css`
- [ ] Criar `frontend/assets/app.js` (módulo ES) com:
    - [ ] Constante `export const API_BASE = 'http://localhost:8000/api';`
    - [ ] Função `export async function healthcheck()` que chama `fetch(API_BASE + '/health')` e retorna o JSON
    - [ ] Nada relacionado a Home/Extrato (F2 estende com guards/Sair; F3/F4 estendem com renderização)
- [ ] Criar `frontend/assets/auth.js` (módulo ES) exportando (RF-007 / CA-F-008):
    - [ ] `export function setCpf(cpf) { sessionStorage.setItem('cpf', cpf); }`
    - [ ] `export function getCpf() { return sessionStorage.getItem('cpf'); }`
    - [ ] `export function clearCpf() { sessionStorage.removeItem('cpf'); }`
    - [ ] `export function requireAuth() { if (!getCpf()) { window.location.href = 'login.html'; } }`

## Fase: Validação cruzada

- [ ] Backend rodando em `:8000` e frontend rodando em `:8080` simultaneamente
- [ ] Abrir `http://localhost:8080/index.html` — console sem erros (CA-F-003)
- [ ] Abrir `http://localhost:8080/extrato.html` — console sem erros (CA-F-004)
- [ ] Abrir `http://localhost:8080/login.html` — console sem erros (esqueleto vazio)
- [ ] No console em `:8080`, executar `await healthcheck()` → recebe `{status: "ok"}` sem erro de CORS (CA-F-005)
- [ ] No console em `:8080`, executar `import('/assets/auth.js').then(m => { m.setCpf('123'); console.log(m.getCpf()); m.clearCpf(); console.log(m.getCpf()); })` → imprime `123` e depois `null` (CA-F-008)
- [ ] Conferir que a estrutura de diretórios do backend bate com [plan.md §3](../../architecture/plan.md)

## Fase: Critérios de Aceite

- [ ] Validar checklist de [Critérios de Aceite da feature](spec.md#5-critérios-de-aceite) (Funcional + Não-funcional + Processo/Arquitetura).
