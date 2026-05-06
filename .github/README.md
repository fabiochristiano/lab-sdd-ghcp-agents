# `.github/` — Configuração do Copilot para SDD

Esta pasta define **como o Copilot deve agir neste repositório**. É a infra de IA que dá suporte ao lab.

> Participante do lab? Comece em [`../lab-guide/README.md`](../lab-guide/README.md).

## Topologia

```
.github/
├── copilot-instructions.md          ← princípios sempre ativos
├── docs/coding-guidelines.md        ← regras de código (referenciadas pelos agents)
├── agents/
│   ├── sdd-implementer.agent.md     ← executa 1 task por vez
│   └── sdd-reviewer.agent.md        ← valida conformidade (não edita código)
└── skills/
    ├── backend-builder/             ← know-how ao tocar backend/app/
    ├── frontend-builder/            ← know-how ao tocar frontend/
    └── quality-security-reviewer/   ← checklist Q&S (usado pelo reviewer)
```

## Como as camadas se empilham

```
copilot-instructions.md   →   agent ativo   →   skill invocada
     (baseline)                 (papel)            (know-how)
```

| Camada | Quando entra em ação |
|--------|---------------------|
| Instructions | Sempre (Ask, Edit, Agent) |
| Agent | Quando o usuário ativa no seletor do Chat |
| Skill | Quando a task envolve o domínio da skill (escopo de pasta) |

## Os dois agents

| Agent | Papel | Ativar quando |
|-------|-------|---------------|
| [`sdd-implementer`](agents/sdd-implementer.agent.md) | Executa **1 task por vez** lendo `docs/3-features/<x>/{spec,tasks}.md`. Cita fonte. | Implementando tasks |
| [`sdd-reviewer`](agents/sdd-reviewer.agent.md) | Valida 3 eixos (spec, tasks, ADRs+plan). Persiste veredito em `docs/reviews/<feature>.md`. **Não edita código de produção.** | Final de cada feature |

### Ciclo

```
implementer → código → reviewer → docs/reviews/<feature>.md
     ↑                                       │
     └─── corrige divergências ←─────────────┘
```

## As três skills

| Skill | Escopo | Invocada por |
|-------|--------|--------------|
| [`backend-builder`](skills/backend-builder/SKILL.md) | `backend/app/` | implementer |
| [`frontend-builder`](skills/frontend-builder/SKILL.md) | `frontend/` | implementer |
| [`quality-security-reviewer`](skills/quality-security-reviewer/SKILL.md) | Cross-cutting (Q&S) | reviewer (auto-revisão opcional pelo implementer) |

## Lab local — sem operações remotas

Os agents **não devem** rodar `git push`, `gh pr create`, publicar em registries, alterar CI/CD. Commits locais quando solicitados — push, não.
