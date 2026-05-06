# Bloco 2 — Implementar `scaffolding-projeto` (F1)

> **Tempo estimado:** 10 min
> **Spec da feature:** [`docs/3-features/f1-scaffolding-projeto/spec.md`](../docs/3-features/f1-scaffolding-projeto/spec.md)
> **Tasks:** [`docs/3-features/f1-scaffolding-projeto/tasks.md`](../docs/3-features/f1-scaffolding-projeto/tasks.md)

## Objetivo do bloco

Entregar o **esqueleto executável** de backend e frontend: `requirements.txt`, `main.py` com `/api/health` e CORS, páginas HTML vazias, `auth.js`/`app.js` utilitários, e o snapshot de dados copiado de `legacy/data/` para `backend/data/`. **Sem regra de negócio.** Nenhuma rota de Home/Extrato aqui — só a fundação.

> **Por que F1 antes das features de negócio?** Porque sem o esqueleto rodando, qualquer erro em F3/F4 viraria caça-bug entre "configuração de ambiente" e "domínio". F1 isola isso.

---

## Como conduzir o Copilot

1. **Abra o Copilot Chat** e confirme que o agent ativo é [`sdd-implementer`](../.github/agents/sdd-implementer.agent.md) (selecionado no Bloco 1).
2. **Dê o prompt único** — nada além disso:

   > *implemente `f1-scaffolding-projeto` seguindo `tasks.md`*

3. O agent vai percorrer as fases definidas em [`tasks.md`](../docs/3-features/f1-scaffolding-projeto/tasks.md) (Backend → Snapshot → Frontend), **uma por vez**, citando spec/ADR e pedindo confirmação a cada plano. Você só revisa diffs e responde "ok" / "ajusta X".
4. Ao concluir cada fase, o agent marca `[x]` em `tasks.md`.


---

## Validações humanas após cada fase

O agent não valida sozinho que o servidor sobe, que o CORS funciona, ou que os `<script type="module">` estão certos. Você faz isso. As três checagens abaixo são os portões antes de seguir.

### Após a fase **Backend — esqueleto + healthcheck**

PowerShell (Windows):
```powershell
pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --port 8000
```

Bash (Linux/macOS/WSL):
```bash
pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --port 8000
```

Em outro terminal: `curl http://localhost:8000/api/health` → `{"status":"ok"}`. Abra `http://localhost:8000/docs` — Swagger deve listar apenas `/api/health`.

### Após a fase **Snapshot de dados**

PowerShell:
```powershell
Get-ChildItem backend/data -Recurse -Filter *.json | Measure-Object
```
Deve listar **6 arquivos** (3 CPFs × `home.json` + `extrato.json`).

### Após a fase **Frontend — esqueleto + assets**

Em outro terminal:

PowerShell (Windows):
```powershell
cd frontend
python -m http.server 8080
```

Bash (Linux/macOS/WSL):
```bash
cd frontend
python3 -m http.server 8080
```

Abra `http://localhost:8080/index.html`, `extrato.html` e `login.html` — todos devem carregar **sem erro no console**. Se aparecer `SyntaxError: Cannot use import statement outside a module`, faltou `type="module"` em algum `<script>` — devolva a mensagem ao agent e peça correção apontando a task afetada.

> O contrato de `app.js`/`auth.js` e o CORS serão exercitados naturalmente no Bloco 3 (login chama a API). Não precisa testar à mão aqui.

---

## Revisão da feature com `sdd-reviewer`

Troque o agent ativo no Copilot Chat para [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md):

> *Revise a feature `f1-scaffolding-projeto` contra `spec.md`, `tasks.md`, ADRs 0001/0002/0003/0004 e `plan.md`. Aponte excessos, faltas e divergências.*

Régua de severidade do lab: `ALTO` corrige agora; `MÉDIO` se sobrar tempo; `BAIXO` ignora.

---

> **Plano B:** `git checkout step-scaffolding-done` e siga para o [Bloco 3 (Login)](02-login-mock.md).
