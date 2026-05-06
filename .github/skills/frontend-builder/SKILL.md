---
name: frontend-builder
description: Guia de construção de frontend HTML+JS puro (sem framework) consumindo APIs REST com Fetch e gráficos via Chart.js. Use quando a task envolver páginas estáticas, scripts ES e estilos. Skill é agnóstica ao projeto; consulte `docs/architecture/plan.md` e ADRs para layout exato, base URL da API, scripts/módulos esperados e padrão de sessão.
---

# Skill: Frontend Builder

Playbook **agnóstico ao projeto** para frontends HTML+JS puro.

## Antes de começar — leia o plan do projeto

Esta skill ensina **o método**. Decisões específicas (lista exata de páginas, nomes dos assets, base URL da API com ou sem `/api`, padrão de sessão, atributos de `<script>`, regras de CORS) vivem em:

- [`docs/architecture/plan.md`](../../../docs/architecture/plan.md) — estrutura, contratos, convenções de implementação
- [`docs/architecture/decisions/`](../../../docs/architecture/decisions/) — ADRs (em especial o de stack do frontend e o de autenticação)
- [`docs/architecture/UX/`](../../../docs/architecture/UX/) — **design system** (tokens, components, styles.css canônico, prints de referência). Antes de tocar HTML/CSS, leia `tokens.md` + `components.md` e inspecione os PNGs.
- `docs/3-features/<feature>/spec.md` — escopo e DoD da task atual

**Em conflito entre esta skill e o plan, o plan vence.**

## Design system — regra de ouro

> HTML monta. CSS já está pronto.

- `frontend/assets/styles.css` é **cópia versionada** de `docs/architecture/UX/styles.css`. Não edite o arquivo do frontend isoladamente.
- Use **somente** os tokens declarados em [`UX/tokens.md`](../../../docs/architecture/UX/tokens.md). Não escreva `color: #xxx`, `font-size: Xpx`, `padding: Xpx` literais — tudo via `var(--token)`.
- Use **somente** as classes catalogadas em [`UX/components.md`](../../../docs/architecture/UX/components.md). Falta um componente? **Pare**, registre em `components.md` + `UX/styles.css` e re-copie para `frontend/assets/styles.css`. Depois codifique a tela.
- CSS local de feature: apenas layout não coberto pelo catálogo (posicionamento, grid específico). Sempre via tokens.

## Stack default

| Camada | Tecnologia | Restrição |
|--------|-----------|-----------|
| Markup | HTML5 semântico | sem template engine |
| Estilo | CSS puro | sem Tailwind/Bootstrap |
| Script | JavaScript ES6+ (módulos nativos) | sem bundler/TypeScript |
| HTTP | `fetch` nativo | sem axios |
| Gráfico | Chart.js via CDN (quando houver gráfico) | sem outras libs |

Servir com `python -m http.server <porta>` na raiz `frontend/` (ou equivalente definido no plan).

## Regra crítica: módulos ES

Se **qualquer** script do projeto usa `import ... from './outro.js'`, **todos** os `<script>` que carregam ou consomem esses módulos precisam declarar `type="module"`:

```html
<script type="module" src="assets/app.js" defer></script>
```

Sem `type="module"`, o navegador joga `Uncaught SyntaxError: Cannot use import statement outside a module`. Confirme no plan se o projeto usa módulos — se sim, **toda página** segue a regra.

## Padrões de código (defaults)

```js
const API_BASE = "http://localhost:<porta>"; // confirme sufixo (/api ou raiz) no plan

async function fetchJson(url) {
  const r = await fetch(url);
  if (!r.ok) {
    const body = await r.json().catch(() => ({}));
    throw new Error(body.erro || `HTTP ${r.status}`);
  }
  return r.json();
}

const fmtBRL = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });
const fmtPct = (n) => `${n.toFixed(2).replace(".", ",")}%`;
```

- `const`/`let`, nunca `var`.
- `async/await`, nunca `.then()`.
- Toda chamada HTTP passa por um helper centralizado (`fetchJson`).
- Toda formatação localizada passa por `Intl.*Format` — nunca concatene `"R$ " + valor` à mão.
- **Nunca** recalcular/somar dados que a API já entrega prontos. Se um campo veio formatado do backend (ex.: `dataExtenso`, `rotuloGrafico`), use direto.

## Regras de UX

- Botões desabilitados durante request.
- Erro de API → mostrar `body.erro` em mensagem visível e **limpar** blocos de dados anteriores para não exibir estado obsoleto.
- Páginas autenticadas chamam o guard de sessão (ex.: `requireAuth()`) **antes** de qualquer chamada de API. O nome e o local desse guard estão no plan/ADR de autenticação.

## Validação

1. Subir o servidor estático na porta definida pelo plan.
2. Acessar via `http://localhost:<porta>/...` — **nunca** `file://`.
3. Testar casos felizes + casos de erro definidos nos critérios funcionais (CFs) da feature.
4. DevTools → Console limpo: sem CORS, sem 404 de assets, sem `SyntaxError` de módulo.

## Anti-padrões

- Adicionar React/Vue/Angular.
- `innerHTML += ...` com string vinda da API → XSS. Use `textContent` ou criar nós.
- Hardcode `"R$ " + valor` — sempre `Intl.NumberFormat`.
- Reformatar no front dado que o backend já entregou pronto (ver ADR de persistência/contratos).
- Esquecer `type="module"` quando há `import` entre arquivos.
- Esquecer de tratar `!response.ok`.
- Hardcode da base URL fora de uma constante única (`API_BASE`).

## Referências (consulte ANTES de codar)

- `docs/architecture/plan.md` — estrutura de `frontend/`, base URL, convenções de scripts
- `docs/architecture/decisions/` — ADR de stack do frontend e de autenticação
- `docs/3-features/<feature>/spec.md` — DoD da task atual
