# Bloco 5 — Implementar `consulta-extrato` (F4)

> **Tempo estimado:** 20 min
> **Spec:** [`docs/3-features/f4-consulta-extrato/spec.md`](../docs/3-features/f4-consulta-extrato/spec.md)
> **Tasks:** [`docs/3-features/f4-consulta-extrato/tasks.md`](../docs/3-features/f4-consulta-extrato/tasks.md)
> **Depende de:** F1, F2, F3

## Objetivo do bloco

Estender a porta hexagonal e o adapter JSON, implementar `GET /api/extrato/{cpf}` (sem filtro de período nesta release) e criar a tela Extrato consumindo a sessão do login mock. O foco aqui é **reaproveitar** a estrutura do Bloco 4 — domínio e porta já existem.

---

## Como conduzir o Copilot

1. Confirme que o agent ativo é `sdd-implementer`.
2. **Dê o prompt único** — nada além disso:

   > *implemente `f4-consulta-extrato` seguindo `tasks.md`*

3. O agent percorre as fases de [`tasks.md`](../docs/3-features/f4-consulta-extrato/tasks.md) (Backend → Frontend), **uma por vez**, citando spec/ADR e pedindo confirmação a cada plano. Você só revisa diffs e responde "ok" / "ajusta X".
4. Ao concluir cada fase, o agent marca `[x]` em `tasks.md`.

---

## Validações humanas após cada fase

### Após a fase **Backend — Endpoint `GET /api/extrato/{cpf}`**

No Swagger (`http://localhost:8000/docs`):

- `GET /api/extrato/11111111111` → 200 com lista de movimentações ordenadas por data **descendente**.
- `GET /api/extrato/99999999999` → 404.

### Após a fase **Frontend — Tela Extrato**

Logado como `11111111111`, clique em **Extratos** na sidebar:

- Lista renderiza agrupada por data, ordem descendente, com badge `ENTRADA`/`SAIDA` e colunas Movimentação / Produto / Instituição / Quantidade / Preço Unitário / Valor Total.
- Item **Início** da sidebar volta para a Home preservando a sessão.
- Botão **Sair** limpa a sessão e leva para `login.html`.
- Para um CPF sem movimentações no snapshot, a tela mostra "Nenhuma movimentação encontrada".

---

## Revisão da feature com `sdd-reviewer`

Troque o agent ativo no Copilot Chat para [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md):

> *Revise `f4-consulta-extrato` contra `spec.md`, `tasks.md`, ADRs relacionadas e `plan.md`. Aponte excessos, faltas e divergências.*

Régua de severidade do lab: `ALTO` corrige agora; `MÉDIO` se sobrar tempo; `BAIXO` ignora.

---

> **Plano B:** `git checkout step-extrato-done`.
