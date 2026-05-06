# Bloco 4 — Implementar `consulta-home` (F3)

> **Tempo estimado:** 25 min
> **Spec:** [`docs/3-features/f3-consulta-home/spec.md`](../docs/3-features/f3-consulta-home/spec.md)
> **Tasks:** [`docs/3-features/f3-consulta-home/tasks.md`](../docs/3-features/f3-consulta-home/tasks.md)
> **Depende de:** F1 (esqueleto + snapshot) e F2 (login + sidebar + sessão)

## Objetivo do bloco

Implementar a **primeira feature de negócio**: porta hexagonal `InvestorRepository`, adapter JSON, endpoint `GET /api/home/{cpf}` e a tela Home consumindo o CPF da **sessão** deixada pelo login (F2).

> **F1 e F2 já deixaram pronto:** `requirements.txt`, `main.py` com `/api/health`+CORS, `index.html` com sidebar/Sair, `auth.js` com `requireAuth()`/`getCpf()` e `app.js` já consumindo esses utilitários. Aqui você **estende** — não recria.

---

## Como conduzir o Copilot

1. Confirme que o agent ativo é `sdd-implementer`.
2. **Dê o prompt único** — nada além disso:

   > *implemente `f3-consulta-home` seguindo `tasks.md`*

3. O agent percorre as fases de [`tasks.md`](../docs/3-features/f3-consulta-home/tasks.md) (Backend → Frontend), **uma por vez**, citando spec/ADR e pedindo confirmação a cada plano. Você só revisa diffs e responde "ok" / "ajusta X".
4. Ao concluir cada fase, o agent marca `[x]` em `tasks.md`.

---

## Validações humanas após cada fase

### Após a fase **Backend — Endpoint `GET /api/home/{cpf}`**

No Swagger (`http://localhost:8000/docs`), com o uvicorn já rodando:

- `GET /api/home/11111111111` → 200 com payload do perfil renda fixa.
- `GET /api/home/33333333333` → 200 com payload do perfil renda variável.
- `GET /api/home/99999999999` → 404 com `{ "erro": "CPF não encontrado", "cpf": "99999999999" }`.

### Após a fase **Frontend — Tela Home**

Logue como `11111111111` em `http://localhost:8080/login.html`:

- Banner, cards (Patrimônio, Carteira, Proventos) e gráfico de evolução renderizam sem erro no console.
- Faça **Sair**, logue como `33333333333` — todos os blocos atualizam para o perfil renda variável.
- Item **Extratos** da sidebar leva a `extrato.html` (a tela ainda não funciona até F4, mas a sessão é preservada).

---

## Revisão da feature com `sdd-reviewer`

Troque o agent ativo no Copilot Chat para [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md):

> *Revise `f3-consulta-home` contra `spec.md`, `tasks.md`, ADRs relacionadas e `plan.md`. Aponte excessos, faltas e divergências.*

Régua de severidade do lab: `ALTO` corrige agora; `MÉDIO` se sobrar tempo; `BAIXO` ignora.

> **Insight do bloco:** o reviewer é um agente **diferente** do implementer — ele não escreve código, só valida conformidade. Espelha o papel humano de revisor de PR no SDD real.

---

> **Plano B:** `git checkout step-home-done` e siga para o [Bloco 5 (Extrato)](04-consulta-extrato.md).
