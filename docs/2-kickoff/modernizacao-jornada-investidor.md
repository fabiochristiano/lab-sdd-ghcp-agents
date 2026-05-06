# Kickoff: Modernização da Jornada do Investidor

> **Status:** Aprovado para execução  
> **Data:** 2026-05-05  
> **Fonte:** [Envisioning](../1-envisioning/modernizacao-jornada-investidor.md) v1.0  
> **Responsável:** Squad de Modernização

---

## Sumário Executivo

Transformar a CLI legada de consulta de jornada do investidor em uma experiência Web (Frontend + API REST) com camada de dados isolada por porta hexagonal. A release entrega **um épico** com **quatro features** — uma habilitadora (scaffolding), uma de porta de entrada (login mock) e duas de produto (Home e Extrato) — consumindo um snapshot curado de homologação com 3 perfis representativos.

O épico tem entrega autônoma — não depende de integração com sistemas internos definitivos, que será tratada em release posterior trocando apenas o adapter de dados (ver [ADR 0002](../architecture/decisions/0002-persistencia-dados.md)).

---

## Diagrama de Dependências

```mermaid
flowchart LR
    F1["F1: Scaffolding do Projeto<br/>(esqueleto + healthcheck + auth.js)<br/>P0 | Squad"]
    F2["F2: Login Mock<br/>(tela login + guards + Sair)<br/>P0 | Squad"]
    F3["F3: Consulta Home<br/>(API + Tela)<br/>P0 | Squad"]
    F4["F4: Consulta Extrato<br/>(API + Tela)<br/>P0 | Squad"]

    F1 --> F2 --> F3 --> F4

    style F1 fill:#4d96ff,color:#fff
    style F2 fill:#4d96ff,color:#fff
    style F3 fill:#ff6b6b,color:#fff
    style F4 fill:#ff6b6b,color:#fff
```

**Legenda:** Azul = habilitadora (sem valor de negócio direto) | Vermelho = P0 de produto.

> Snapshot de dados (`data/<cpf>/`) e CLI legada (`legacy/`) são pré-condições versionadas do projeto e não entram na priorização do épico.

---

## Estrutura de Épicos e Features

### Teste de Granularidade

| Critério | Resultado |
|----------|-----------|
| Entrega independente do épico? | Sim. Login + Home + Extrato = jornada completa de consulta autenticada (mock). |
| Propriedade distinta entre features? | Sim, mesmo squad. F3 e F4 são fatias verticais (API + UI); F2 é fatia só de frontend; F1 é habilitadora. |
| Timeline próprio? | F1 → F2 → F3 → F4 em sequência. F1 entrega `auth.js`; F2 entrega login + guards; F3/F4 consomem sessão. |
| Existência autônoma da feature? | F1 não entrega valor de negócio. F2 entrega login mock testavél isoladamente. F3 entrega Home consumindo sessão. F4 estende porta criada em F3. |

**Decisão:** 1 épico, 4 features. F1 isolada do domínio; F2 isola login mock para não contaminar F3/F4; F3 introduz porta `InvestorRepository`; F4 estende.

---

## Épico 1: Web da Jornada do Investidor

> **Prioridade:** P0  
> **Objetivo:** Substituir a CLI legada por uma experiência Web com 2 telas e 2 endpoints REST, consumindo o snapshot de homologação.  
> **Sem este épico, a modernização não acontece.**

### Resumo do Fluxo

```
Investidor abre o portal -> login.html
  -> Informa CPF + senha (mock; F2)
  -> sessionStorage.cpf = CPF; redireciona para index.html
  -> Home lê CPF da sessão e chama GET /api/home/{cpf} (F3)
  -> Renderiza patrimônio, carteira, evolução
  -> Click no item "Extratos" da sidebar -> extrato.html (F4)
  -> GET /api/extrato/{cpf}
  -> Renderiza movimentações agrupadas por data
  -> "Sair" limpa sessão e volta para login.html
```

---

### F1: Scaffolding do Projeto

| Campo | Valor |
|-------|-------|
| **Prioridade** | P0 (habilitadora) |
| **Responsável** | Squad |
| **Depende de** | — |
| **Bloqueia** | F2, F3, F4 |
| **Risco** | Baixo |
| **Spec** | [`f1-scaffolding-projeto/spec.md`](../3-features/f1-scaffolding-projeto/spec.md) |
| **Tasks** | [`f1-scaffolding-projeto/tasks.md`](../3-features/f1-scaffolding-projeto/tasks.md) |

**Descrição:** Criar a estrutura mínima de backend (FastAPI + `requirements.txt` + `GET /api/health` + CORS) e frontend (`login.html`, `index.html`, `extrato.html` esqueletos; `assets/app.js` com `API_BASE`; `assets/auth.js` com utilitários de sessão; `assets/styles.css`; Chart.js via CDN). Sem regras de negócio nem UI funcional. Critério: backend e frontend sobem localmente, frontend chama `/api/health` sem CORS, e `auth.js` expõe setCpf/getCpf/clearCpf/requireAuth.

---

### F2: Login Mock

| Campo | Valor |
|-------|-------|
| **Prioridade** | P0 (porta de entrada) |
| **Responsável** | Squad |
| **Depende de** | F1 (auth.js disponível; esqueleto de páginas) |
| **Bloqueia** | F3, F4 (precisam de sessão + botão Sair padronizados) |
| **Risco** | Baixo |
| **Spec** | [`f2-login-mock/spec.md`](../3-features/f2-login-mock/spec.md) |
| **Tasks** | [`f2-login-mock/tasks.md`](../3-features/f2-login-mock/tasks.md) |

**Descrição:** Implementar `login.html` com form CPF + senha (qualquer), persistindo CPF em `sessionStorage` e redirecionando para `index.html`. Aplicar `requireAuth()` em Home/Extrato e adicionar botão **Sair** no cabeçalho de ambas. 100% frontend; sem endpoint de login no backend (ver [ADR 0004](../architecture/decisions/0004-login-mockado.md)).

---

### F3: Consulta Home

| Campo | Valor |
|-------|-------|
| **Prioridade** | P0 |
| **Responsável** | Squad |
| **Depende de** | F1, F2 (esqueleto + sessão + Sair) |
| **Bloqueia** | F4 (Extrato reusa a porta `InvestorRepository`) |
| **Risco** | Baixo |
| **Spec** | [`f3-consulta-home/spec.md`](../3-features/f3-consulta-home/spec.md) |
| **Tasks** | [`f3-consulta-home/tasks.md`](../3-features/f3-consulta-home/tasks.md) |

**Descrição:** Implementar `GET /api/home/{cpf}` (FastAPI + Pydantic) e estender `index.html` consumindo o endpoint, com CPF lido de `auth.getCpf()`. Introduz a porta `InvestorRepository` e o adapter `JsonInvestorRepository` ([ADR 0002](../architecture/decisions/0002-persistencia-dados.md)).

---

### F4: Consulta Extrato

| Campo | Valor |
|-------|-------|
| **Prioridade** | P0 |
| **Responsável** | Squad |
| **Depende de** | F3 (porta `InvestorRepository` já existir), F2 (sessão + Sair) |
| **Bloqueia** | — |
| **Risco** | Baixo |
| **Spec** | [`f4-consulta-extrato/spec.md`](../3-features/f4-consulta-extrato/spec.md) |
| **Tasks** | [`f4-consulta-extrato/tasks.md`](../3-features/f4-consulta-extrato/tasks.md) |

**Descrição:** Estender a porta `InvestorRepository` com `get_extrato`, implementar `GET /api/extrato/{cpf}` (sem query params nesta release) e estender `extrato.html` com agrupamento por data e badges de natureza. CPF lido da sessão; navegação ocorre pela sidebar (sem botão **Voltar para Home** inline). Filtro por período está fora do escopo desta release.

---

## Ordem de Execução

1. **F1 — Scaffolding do Projeto** (sem domínio; entrega capacidade de produção + `auth.js`)
2. **F2 — Login Mock** (tela de login + guards + Sair em Home/Extrato)
3. **F3 — Consulta Home** (introduz domínio, porta e adapter; consome sessão)
4. **F4 — Consulta Extrato** (estende a porta criada em F3; consome sessão)

> Cada feature segue seu próprio ciclo `sdd-implementer` → `sdd-reviewer` → correção → fechamento.

---

## Fora do Escopo deste Épico

- Autenticação real (login desta release é mock 100% frontend — ver [ADR 0004](../architecture/decisions/0004-login-mockado.md))
- Persistência transacional em banco
- Integração com sistemas internos definitivos (substitui o adapter JSON em release posterior)
- Paginação, exportação, multiusuário simultâneo, deploy em produção

---

## Referências

- [Envisioning](../1-envisioning/modernizacao-jornada-investidor.md)
- [Plano de arquitetura](../architecture/plan.md)
