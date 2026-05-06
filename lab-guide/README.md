# Lab — Modernização Guiada por Specs com GitHub Copilot

> **Duração:** 90 minutos 
> **Formato:** Hands-on, instrutor + participantes
> **Pré-requisito:** GitHub Copilot habilitado (Agent mode), Python 3.11+, Git

---

## 1. Sobre este lab

Este lab simula um **cenário real de modernização**: uma instituição financeira mantém uma aplicação Python CLI legada que entrega dados consolidados de investidor (patrimônio, carteira, proventos, extrato). O objetivo é modernizá-la em uma arquitetura Web (Frontend + API REST + camada de dados isolada por porta hexagonal).

O participante **não escreve código manualmente**. Ele atua como **engenheiro de software guiado por specs**:

1. Lê o cenário de negócio em [`../docs/1-envisioning/modernizacao-jornada-investidor.md`](../docs/1-envisioning/modernizacao-jornada-investidor.md).
2. Entende a arquitetura proposta em [`../docs/architecture/plan.md`](../docs/architecture/plan.md) e nas ADRs.
3. Ativa o **agent customizado `sdd-implementer`** (definido em [`../.github/agents/sdd-implementer.agent.md`](../.github/agents/sdd-implementer.agent.md)) e pede que ele execute as tasks descritas em [`../docs/3-features/`](../docs/3-features/), seguindo specs e ADRs.
4. Ao final de cada feature, **troca o agent ativo** para [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md) e revisa o que foi gerado contra spec, tasks, plan e ADRs.
5. Corrige divergências apontadas (voltando ao implementer) e itera.

> **Insight central do lab:** quando as specs e ADRs estão bem escritas, o trabalho do desenvolvedor migra de "escrever código" para "**dirigir** a geração de código", revisando e validando contra contratos.

### Os dois agents do lab

| Agent | Papel | Quando ativar |
|-------|-------|---------------|
| [`sdd-implementer`](../.github/agents/sdd-implementer.agent.md) | Executa **uma task por vez**, citando spec/ADR. Pode invocar as skills [`backend-builder`](../.github/skills/backend-builder/SKILL.md) e [`frontend-builder`](../.github/skills/frontend-builder/SKILL.md). | Durante a implementação das tasks (Blocos 2 a 5) |
| [`sdd-reviewer`](../.github/agents/sdd-reviewer.agent.md) | Valida conformidade integral com spec, tasks, plan e ADRs. **Não escreve código** — só aponta `EXCESSO`/`FALTA`/`DIVERGÊNCIA`. | Ao final de cada feature, antes do checkpoint |

> **Sobre os agents:** nenhum dos dois é mágica — são **prompts de sistema** que codificam a disciplina SDD. Você verá ao longo do lab que os próprios agents são artefatos de SDD: specs do comportamento esperado de uma IA.

---

## 2. Objetivos pedagógicos

Ao final, o participante será capaz de:

- [ ] Reconhecer a estrutura de um repositório que segue **Spec-Driven Development** (envisioning, ADRs, specs por feature, tasks).
- [ ] Ativar e usar um **agent customizado** do GitHub Copilot que codifica a disciplina SDD.
- [ ] Identificar quando o Copilot precisa de mais contexto e refinar o prompt apontando para a spec/ADR correta.

---

## 3. Agenda (90 min)


| Bloco | Tempo | Conteúdo | Documento |
|------|------|----------|-----------|
| 1. Setup e exploração | 10 min | Clonar repo, rodar legado, navegar `docs/` (envisioning, kickoff, ADRs, specs F1–F4) | [`00-setup.md`](00-setup.md) |
| 2. Implementar `f1-scaffolding-projeto` | 10 min | Esqueleto backend (`/api/health`, CORS) + esqueleto frontend (`auth.js`, páginas vazias) + snapshot de dados | [`01-scaffolding.md`](01-scaffolding.md) |
| 3. Implementar `f2-login-mock` | 10 min | Tela de login, guards, sidebar e botão Sair | [`02-login-mock.md`](02-login-mock.md) |
| 4. Implementar `f3-consulta-home` | 25 min | Porta hexagonal + adapter JSON + `GET /api/home/{cpf}` + render Home | [`03-consulta-home.md`](03-consulta-home.md) |
| 5. Implementar `f4-consulta-extrato` | 20 min | Estender porta + `GET /api/extrato/{cpf}` + tela Extrato | [`04-consulta-extrato.md`](04-consulta-extrato.md) |
| 6. Validação e contratos | 10 min | Swagger, testes manuais, comparação antes/depois | [`05-validacao.md`](05-validacao.md) |
| 7. Encerramento e retrospectiva | 5 min | Discussão, próximos passos, perguntas | [`06-encerramento.md`](06-encerramento.md) |

---

## 4. Estrutura desta pasta

```
lab-guide/
├── README.md                 # você está aqui
├── 00-setup.md               # Bloco 1
├── 01-scaffolding.md         # Bloco 2 — F1
├── 02-login-mock.md          # Bloco 3 — F2
├── 03-consulta-home.md       # Bloco 4 — F3
├── 04-consulta-extrato.md    # Bloco 5 — F4
├── 05-validacao.md           # Bloco 6
├── 06-encerramento.md        # Bloco 7
└── troubleshooting.md        # plano B (snapshots, problemas comuns)
```

> Não existe pasta `prompts/` neste lab. **A fonte da verdade são as `spec.md` e `tasks.md` de cada feature** em [`docs/3-features/`](../docs/3-features/). O agent `sdd-implementer` lê esses arquivos sozinho — você só aponta a feature.

### Prompts gatilho (cheatsheet)

Use estes prompts curtos no Copilot Chat (com o agent `sdd-implementer` ativo):

```
Implemente a feature `f1-scaffolding-projeto` seguindo `tasks.md`.
Implemente a feature `f2-login-mock` seguindo `tasks.md`.
Implemente a feature `f3-consulta-home` seguindo `tasks.md`.
Implemente a feature `f4-consulta-extrato` seguindo `tasks.md`.
```

E para revisar (com o agent `sdd-reviewer`):

```
Revise a feature `f<N>-<nome>` contra spec, tasks, ADRs e plan.md.
```

---

## 5. Pré-requisitos do participante

| Item | Como verificar |
|------|----------------|
| Python 3.11 ou superior | `python --version` |
| Git | `git --version` |
| VS Code | abrir editor |
| GitHub Copilot habilitado em modo Agent | painel do Copilot mostra "Agent" como modo disponível |
| Navegador moderno (Chrome/Edge) | abrir aba |
| Terminal PowerShell ou Bash | qualquer um serve |

> Em caso de qualquer pré-requisito faltando, ver [`troubleshooting.md`](troubleshooting.md).

---

## 6. Plano B (snapshots por checkpoint)

Caso um participante trave em algum bloco com código, branches do tipo `step-<feature>-done` permitem pular para o próximo checkpoint sem perder o ritmo da turma. O Bloco 1 é apenas setup local (sem código gerado), por isso não tem snapshot.

| Branch | Estado |
|--------|--------|
| `step-scaffolding-done` | Final do Bloco 2 (F1) |
| `step-login-done` | Final do Bloco 3 (F2) |
| `step-home-done` | Final do Bloco 4 (F3) |
| `step-extrato-done` | Final do Bloco 5 (F4) |

Detalhes em [`troubleshooting.md`](troubleshooting.md).

---

## 7. Para o instrutor

- Demonstrar **uma vez** o ciclo completo (ler spec → prompt-ar Copilot → revisar diff → validar) antes do Bloco 2.
- Reservar 1–2 min ao final de cada bloco para perguntas e comparação de soluções entre participantes (o Copilot pode gerar variações).
- Insistir no hábito de **citar a spec/ADR no prompt** quando o Copilot divergir do contrato.
