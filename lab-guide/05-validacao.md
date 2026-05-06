# Bloco 6 — Validação e Contratos

> **Tempo estimado:** 5 min

## Objetivo

Comparar o **antes** (CLI legada) com o **depois** (Web + API) e fechar o ciclo SDD vivido no lab.

> **Pré-requisito:** ao final dos Blocos 2, 3, 4 e 5 cada feature já passou pelo [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md) — a conformidade técnica (spec, CAs, ADRs, hexagonal) já foi validada lá. Este bloco é a validação **humana de aprendizado**.

### O ciclo SDD vivido no lab

```
sdd-implementer  →  código  →  sdd-reviewer  →  veredito
     ↑                                              │
     └──────────────  correções  ←─────────────────┘
```

- **`sdd-implementer`** executa uma task por vez citando spec/ADR.
- **`sdd-reviewer`** valida a feature inteira contra spec, tasks, plan e ADRs — **não escreve código**.
- Severidade: ALTO corrige sempre, MÉDIO se houver tempo, BAIXO ignora no lab.

---

## Exercício — Antes × Depois

Mantenha `uvicorn` (`:8000`) e `python -m http.server` (`:8080`) rodando dos blocos anteriores. Em um terceiro terminal, rode o legado:

```powershell
python legacy/legacy_app.py --cpf 11111111111 --extrato
```

Em paralelo, abra `http://localhost:8080/login.html`, logue como `11111111111` e percorra **Home → Extratos → Início**.

---

> **Para levar:** quando a spec é boa, o agent é executor. Quando a spec é ruim, o agent é adivinho. SDD não substitui design — acelera quem já pensa em design.
