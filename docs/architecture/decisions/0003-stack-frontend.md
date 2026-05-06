# Stack do Frontend

**Status**: Aceito  
**Data**: 2026-05-04

## Contexto

O frontend desta release exibe duas telas (Home e Extrato), consumindo a API REST do backend. O escopo é restrito a um portal de homologação que o time interno e um grupo limitado de usuários acessam para validar a experiência antes da integração com os sistemas internos definitivos.

O time mantenedor é majoritariamente backend Python e não há, neste momento, justificativa para introduzir uma toolchain frontend complexa. A próxima release pode considerar uma evolução para SPA caso o portfólio de telas cresça.

## Prioridades e Requisitos (ordenados)

1. **Custo operacional baixo** — Sem build, sem bundler, sem dependência de Node em homologação. Reduz superfície de manutenção e simplifica deploy.
2. **Tempo de implementação curto** — Esta release entrega 2 telas. Não há volume que justifique infraestrutura de SPA.
3. **Aderência aos contratos da API** — O consumo da API deve ser direto e legível, sem camadas intermediárias que ofusquem o contrato.
4. **Visualizações simples** — Cartões, listas e gráfico de evolução patrimonial. Sem necessidade de biblioteca pesada de UI.
5. **Caminho claro de evolução** — A escolha não deve impedir uma migração futura para SPA caso a release seguinte introduza muitas telas novas.

## Opções consideradas

### Opção 1: HTML + JavaScript puro (Fetch API)

Páginas estáticas (`index.html`, `extrato.html`) com `assets/app.js` consumindo a API via `fetch`. Servidor estático em homologação.

**Avaliação contra prioridades**:
- **Custo operacional**: zero build, zero dependência de Node. ✅
- **Tempo de implementação**: 2 páginas + 1 arquivo JS atende a release. ✅
- **Aderência aos contratos**: chamadas `fetch` mapeiam 1:1 para o contrato OpenAPI. ✅
- **Visualizações**: gráfico via biblioteca leve carregada por CDN (ex.: Chart.js). ✅
- **Caminho de evolução**: trivial migrar páginas isoladas para SPA depois, se necessário. ✅

### Opção 2: Alpine.js (via CDN)

Reatividade declarativa em HTML, sem build.

**Avaliação contra prioridades**:
- **Custo operacional**: ✅
- **Tempo de implementação**: ✅
- **Aderência aos contratos**: ✅, mas adiciona conceito novo ao time backend.
- **Visualizações**: igual à opção 1.
- **Caminho de evolução**: ✅
- **Custo de aprendizado**: ⚠️ introduz diretivas que o time não conhece.

### Opção 3: React + Vite

Stack moderno com componentes e hot reload.

**Avaliação contra prioridades**:
- **Custo operacional**: ❌ exige Node, npm e bundler em homologação.
- **Tempo de implementação**: ⚠️ scaffold, dependências e CI consomem tempo desproporcional ao escopo de 2 telas.
- **Aderência aos contratos**: ✅ (com client gerado a partir do OpenAPI).
- **Visualizações**: ✅ (Recharts).
- **Caminho de evolução**: ✅, mas a evolução pode ser feita também a partir da opção 1 quando justificada.

## Decisão

**HTML + JavaScript puro** com Fetch API, servido por servidor estático simples em homologação. Para o gráfico de evolução patrimonial, usar **Chart.js carregado por CDN** dentro do `index.html` — sem instalação local de pacotes.

A escolha minimiza custo operacional e tempo de implementação para o escopo atual (2 telas, baixo volume de homologação) e mantém caminho aberto para migrar a SPA quando o portfólio justificar.

## Notas de Implementação

- Estrutura sugerida (forma final ao fim do épico — F1 entrega esqueleto, F2 entrega login, F3/F4 estendem Home/Extrato):
  ```
  frontend/
  ├── login.html       # tela de login mock (F2)
  ├── index.html       # Home: banner, cards, gráfico (F3)
  ├── extrato.html     # Extrato: lista agrupada por data (F4)
  └── assets/
      ├── app.js       # bootstrap de Home/Extrato + fetch + render (módulo ES)
      ├── auth.js      # setCpf/getCpf/clearCpf/requireAuth via sessionStorage (F1)
      ├── login.js     # submit do form de login (F2)
      └── styles.css   # cópia de docs/architecture/UX/styles.css (design system)
  ```
- Servidor estático em homologação: `python -m http.server 8080` (a partir de `frontend/`). Em produção futura, qualquer servidor estático (Nginx, Static Web App) atende.
- URL base da API configurável no topo de `app.js` (`const API_BASE = 'http://localhost:8000/api'`).
- Backend deve habilitar CORS para a origem do portal (ver ADR 0001).
- Gráfico via Chart.js: `<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>`.

## Referências

- https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- https://www.chartjs.org/
- [ADR 0001 — Stack do Backend](0001-stack-backend.md)
