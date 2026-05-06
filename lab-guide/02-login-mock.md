# Bloco 3 — Implementar `login-mock` (F2)

> **Tempo estimado:** 10 min
> **Spec:** [`docs/3-features/f2-login-mock/spec.md`](../docs/3-features/f2-login-mock/spec.md)
> **Tasks:** [`docs/3-features/f2-login-mock/tasks.md`](../docs/3-features/f2-login-mock/tasks.md)
> **Depende de:** F1 (esqueleto frontend e `auth.js` já entregues)

## Objetivo do bloco

Entregar a **porta de entrada autenticada** que F3 e F4 vão consumir: tela `login.html` com form CPF+senha, persistência do CPF em `sessionStorage`, guard `requireAuth()` aplicado em `index.html`/`extrato.html`, sidebar **Início**/**Extratos** e botão **Sair**.

> **Nada de backend nesta feature.** F2 é 100% frontend (ver [ADR 0004](../docs/architecture/decisions/0004-login-mockado.md)). Senha é ignorada; CPF é validado por "11 dígitos numéricos".

---

## Como conduzir o Copilot

1. Confirme que o agent ativo é `sdd-implementer`.
2. **Dê o prompt único** — nada além disso:

   > *implemente `f2-login-mock` seguindo `tasks.md`*

3. O agent percorre as fases de [`tasks.md`](../docs/3-features/f2-login-mock/tasks.md) (Tela de Login → Guards/sidebar/Sair), **uma por vez**, citando spec/ADR e pedindo confirmação a cada plano. Você só revisa diffs e responde "ok" / "ajusta X".
4. Ao concluir cada fase, o agent marca `[x]` em `tasks.md`.

---

## Validações humanas após cada fase

### Após a fase **Tela de Login**

Em `http://localhost:8080/login.html`:

- CPF `123.456.789-00` (10 dígitos) → mensagem inline "CPF inválido", permanece na tela.
- CPF `11111111111` + qualquer senha → redireciona para `index.html`.

### Após a fase **Guards, sidebar e botão Sair**

- Acesso direto a `http://localhost:8080/index.html` ou `extrato.html` **sem sessão** → redireciona para `login.html`.
- Após login, sidebar mostra **Início** ativo na Home e **Extratos** ativo no Extrato.
- Botão **Sair** → limpa sessão e volta para `login.html`. Tentar voltar pela URL → guard redireciona de novo.

---

## Revisão da feature com `sdd-reviewer`

Troque o agent ativo no Copilot Chat para [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md):

> *Revise `f2-login-mock` contra `spec.md`, `tasks.md`, [ADR 0004](../docs/architecture/decisions/0004-login-mockado.md) e `plan.md`. Aponte excessos, faltas e divergências.*

Régua de severidade do lab: `ALTO` corrige agora; `MÉDIO` se sobrar tempo; `BAIXO` ignora.

---

> **Plano B:** `git checkout step-login-done` e siga para o [Bloco 4 (Home)](03-consulta-home.md).
