# LAB — Spec-Driven Development com GitHub Copilot

> Modernização guiada por specs: de uma CLI Python legada para uma arquitetura Web (Frontend + API REST + porta hexagonal), com agents customizados do Copilot dirigindo a geração de código.

## Para quem está aqui

| Você é… | Comece em |
|---------|-----------|
| **Participante do lab** | [`lab-guide/README.md`](lab-guide/README.md) — instruções passo a passo (90 min) |
| **Curioso sobre o cenário** | [`docs/1-envisioning/modernizacao-jornada-investidor.md`](docs/1-envisioning/modernizacao-jornada-investidor.md) |
| **Curioso sobre a arquitetura** | [`docs/architecture/plan.md`](docs/architecture/plan.md) e ADRs em [`docs/architecture/decisions/`](docs/architecture/decisions/) |
| **Curioso sobre os agents/skills** | [`.github/README_AGENTS.md`](.github/README_AGENTS.md) |

## Estrutura

```
LAB-Agents-SDD/
├── .github/         # agents, skills, instructions do Copilot
├── docs/            # envisioning, ADRs, plan, specs e tasks por feature
├── legacy/          # CLI Python legada (em produção) + snapshot data/
├── lab-guide/       # roteiro do lab (7 blocos: 00–06 + troubleshooting)
├── backend/         # ← criado pelo participante durante o lab
└── frontend/        # ← criado pelo participante durante o lab
```

## Pré-requisitos

- Python 3.11+
- Git
- VS Code com GitHub Copilot habilitado em **Agent mode**

## Lab local — sem operações remotas

Este repositório é cenário didático. Os agents e o participante **não** executam `git push`, `gh pr create`, `docker push` ou qualquer publicação. Commits locais são permitidos quando solicitados.

## Licença

Material didático interno.
