# Spec: Scaffolding do Projeto

> **Feature**: `f1-scaffolding-projeto`  
> **Status:** Em planejamento  
> **Prioridade:** P0 (habilitador)  
> **Última atualização:** 2026-05-05  

---

## 1. Contexto

O projeto da nova jornada do investidor é "greenfield" do ponto de vista do código (apesar do legado em `legacy/` continuar disponível). Antes de implementar regras de negócio, é preciso ter **estrutura mínima** rodando: backend respondendo, frontend servindo, integração entre ambos sem erro de CORS.

Esta feature **não** entrega valor de negócio — entrega capacidade de produção. Sem ela, F2 (Login mock), F3 (Home) e F4 (Extrato) não conseguiriam separar problemas reais de domínio de problemas de configuração de ambiente.

Decisões técnicas que governam esta feature:

- [ADR 0001 — Stack do Backend](../../architecture/decisions/0001-stack-backend.md)
- [ADR 0002 — Persistência de Dados](../../architecture/decisions/0002-persistencia-dados.md)
- [ADR 0003 — Stack do Frontend](../../architecture/decisions/0003-stack-frontend.md)
- [ADR 0004 — Login Mockado](../../architecture/decisions/0004-login-mockado.md)
- [Plano de Arquitetura](../../architecture/plan.md) §3 (estrutura de diretórios)

---

## 2. Objetivo

Entregar um esqueleto executável do backend e do frontend, com **um único endpoint de healthcheck** no servidor e páginas estáticas estruturadas (vazias do ponto de vista de negócio) no cliente, mais o **utilitário `auth.js`** que F2 (Login) e demais páginas consumirão, prontas para receber as features F2, F3 e F4 sem que ninguém precise mais "criar diretório", "instalar pacote" ou "configurar CORS".

---

## 3. Escopo

**Inclui:**

- Estrutura de diretórios do backend (`backend/app/{domain/models, domain/ports, adapters/outbound}`) conforme [plan.md §3](../../architecture/plan.md).
- `backend/requirements.txt` com FastAPI, Uvicorn e Pydantic v2.
- `backend/app/main.py` com app FastAPI, `CORSMiddleware` habilitado para `http://localhost:8080` e endpoint `GET /api/health`.
- Estrutura do frontend (`frontend/{index.html, extrato.html, login.html, assets/}`) conforme [plan.md §3](../../architecture/plan.md).
- `frontend/assets/app.js` com `API_BASE = 'http://localhost:8000/api'` e função utilitária de healthcheck (chama `/api/health`).
- `frontend/assets/auth.js` com utilitários de sessão: `setCpf`, `getCpf`, `clearCpf`, `requireAuth` (sem UI; consumido por F2/F3/F4 — ver [ADR 0004](../../architecture/decisions/0004-login-mockado.md)).
- `frontend/assets/styles.css` copiado de [`docs/architecture/UX/styles.css`](../../architecture/UX/styles.css) (fonte canônica do design system: tokens + componentes).
- Chart.js carregado via CDN no `<head>` de `index.html` e `extrato.html`.
- Snapshot de homologação disponibilizado para o backend: copiar `legacy/data/` para `backend/data/` (espelho do banco de produção usado pela aplicação legada).

**Não inclui:**

- Rotas `/api/home/*` ou `/api/extrato/*` — são de F3 e F4.
- Modelos Pydantic de domínio (Investor, Carteira, Extrato) — F3 e F4.
- Adapter `JsonInvestorRepository` — F3 introduz.
- Renderização de gráficos, listas, badges — F3 e F4.
- UI de login (`login.html` + `login.js`) e guards/botão Sair em páginas — são de F2 (login-mock).
- Autenticação real, deploy, CI/CD.

---

## 4. Requisitos Funcionais

- **RF-001:** O backend DEVE expor `GET /api/health` retornando `200` com body `{"status": "ok"}`.
- **RF-002:** O backend DEVE habilitar CORS para `http://localhost:8080` permitindo `GET`.
- **RF-003:** O backend DEVE expor Swagger em `http://localhost:8000/docs` listando ao menos a rota `/api/health`.
- **RF-004:** O frontend DEVE servir `index.html` e `extrato.html` em `http://localhost:8080/` sem retornar 404 nos assets referenciados (CSS, JS, Chart.js).
- **RF-005:** O frontend DEVE conseguir executar `fetch(API_BASE + '/health')` no console do navegador, recebendo `{status: "ok"}` sem erro de CORS.
- **RF-006:** O diretório `backend/data/<cpf>/` DEVE conter `home.json` e `extrato.json` para os 3 CPFs do snapshot, idênticos aos arquivos em `legacy/data/<cpf>/`.
- **RF-007:** O frontend DEVE prover `frontend/assets/auth.js` exportando as funções `setCpf(cpf)`, `getCpf()`, `clearCpf()` e `requireAuth()`, com persistência em `sessionStorage` (chave `cpf`). Não há UI nesta feature — apenas o módulo utilitário.

---

## 5. Critérios de Aceite

A feature é considerada **concluída** quando todos os itens abaixo são verdadeiros. O agent `sdd-implementer` executa contra esta lista; o `sdd-reviewer` valida.

### 5.1 Funcional (comportamento observável)

| ID | Cenário | Esperado |
|----|---------|----------|
| **CA-F-001** | `curl http://localhost:8000/api/health` | `200 {"status":"ok"}` |
| **CA-F-002** | Acesso a `http://localhost:8000/docs` | Swagger UI carrega e lista `GET /api/health` |
| **CA-F-003** | Acesso a `http://localhost:8080/index.html` | HTML carrega; console sem erros |
| **CA-F-004** | Acesso a `http://localhost:8080/extrato.html` | HTML carrega; console sem erros |
| **CA-F-005** | No console em `:8080`, `fetch('http://localhost:8000/api/health')` | Resposta 200 sem erro de CORS |
| **CA-F-006** | `pip install -r backend/requirements.txt` em ambiente limpo | Conclui sem erro |
| **CA-F-007** | `dir backend/data/11111111111/home.json` (e dos demais CPFs) | Arquivo existe e é byte-a-byte igual ao de `legacy/data/...` |
| **CA-F-008** | No console em `:8080`: `import('/assets/auth.js').then(m => { m.setCpf('123'); return m.getCpf(); })` | Resolve com `"123"`; `m.clearCpf(); m.getCpf()` retorna `null` |

### 5.2 Não-funcional / qualidade observável

- [ ] Um desenvolvedor que clona o repositório sobe backend e frontend e valida o healthcheck em **menos de 5 minutos**.
- [ ] Implementar F3 (Home) **não exige** criar diretório novo nem ajustar CORS.
- [ ] `uvicorn app.main:app` sobe sem erro; `:8080` carrega sem erro de console.

### 5.3 Processo, escopo e arquitetura

- [ ] Todas as tasks de [`tasks.md`](tasks.md) marcadas `[x]`.
- [ ] **RF-001 a RF-007** implementados.
- [ ] Estrutura de diretórios bate com [plan.md §3](../../architecture/plan.md).
- [ ] ADRs [0001](../../architecture/decisions/0001-stack-backend.md), [0002](../../architecture/decisions/0002-persistencia-dados.md), [0003](../../architecture/decisions/0003-stack-frontend.md) respeitados.
- [ ] Itens de **§6 — Não-Escopo** NÃO foram implementados.
- [ ] Sem `TODO`/`FIXME` ou código morto; sem dependência fora de `requirements.txt`.

---

## 6. Não-Escopo Explícito

- **Rotas de negócio**: somente `/api/health`. Qualquer endpoint adicional pertence a F3/F4.
- **Modelagem de domínio**: nenhum modelo Pydantic é criado nesta feature.
- **Lógica de UI**: páginas têm apenas estrutura HTML básica e linkagem de scripts/styles. Nada de formulários funcionais ou renderização condicional.
- **UI de login, guards, botão Sair**: pertencem a F2 (login-mock).
- **Testes automatizados**: validados manualmente via CA-F-001..CA-F-008. Esta release não exige unit tests.

---

## Referências

- [Kickoff](../../2-kickoff/modernizacao-jornada-investidor.md)
- [Plano de Arquitetura](../../architecture/plan.md)
- [ADR 0001](../../architecture/decisions/0001-stack-backend.md), [ADR 0002](../../architecture/decisions/0002-persistencia-dados.md), [ADR 0003](../../architecture/decisions/0003-stack-frontend.md), [ADR 0004](../../architecture/decisions/0004-login-mockado.md)
