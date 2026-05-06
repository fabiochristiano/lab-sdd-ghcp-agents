# Revisão — feature `f2-login-mock`

> Data: 2026-05-06 · Revisor: sdd-reviewer

🎯 Alvo
- `frontend/login.html`
- `frontend/assets/login.js`
- `frontend/index.html`
- `frontend/extrato.html`
- `frontend/assets/app.js`
- `docs/3-features/f2-login-mock/tasks.md` (status das fases)

📚 Fontes
- Spec: `docs/3-features/f2-login-mock/spec.md` (RF-001..RF-010, CA-F-001..CA-F-012)
- Tasks: `docs/3-features/f2-login-mock/tasks.md`
- Plan: `docs/architecture/plan.md` §3 (estrutura), §7.2 (frontend)
- ADRs: 0004 (login mockado, 100% frontend, sem chamada de API)
- UX: `docs/architecture/UX/components.md`, `UX/styles.css`

✅ Conformidade
- `login.html`: título "Acessar a Área do Investidor" (RF-001b/CA-F-001), aviso de mock visível (RF-002), form com CPF/senha/Entrar, área de erro inline, `<script type="module" src="assets/login.js">` (plan §7.2).
- `login.js`: importa `setCpf` de `./auth.js`, normaliza com `replace(/\D/g, '')`, valida 11 dígitos, exibe "CPF inválido" sem persistir em caso inválido, chama `setCpf` + redireciona em sucesso (RF-003, RF-005, CA-F-002, CA-F-003, CA-F-004).
- `app.js`: importa `requireAuth/getCpf/clearCpf`, chama `requireAuth()` antes de qualquer chamada de API, handler de SAIR limpa sessão e redireciona (RF-007, RF-008, RF-009, CA-F-006..CA-F-009).
- `index.html`/`extrato.html`: `data-page` correto, sidebar `.sidebar` + `.sidebar__link`/`--active` conforme catálogo (RF-010, CA-F-011, CA-F-012), link SAIR no `.topbar`.
- Composição usa apenas componentes catalogados (`.field`, `.btn`, `.sidebar`, `.topbar`, `.container`, `.muted`, `.text-cyan`); nenhum CSS adicional foi introduzido (spec §3.1 / §5.3).
- ADR 0004 respeitado: zero `fetch` em `login.js`/`login.html`; `sessionStorage` chave `cpf`; nenhum endpoint de login no backend.
- Estrutura `frontend/assets/{app.js, auth.js, login.js, styles.css}` corresponde a plan §3.

⚠️ Divergências

1. **[BAIXO][EXCESSO] `<body data-page="login">` em `frontend/login.html:9`**.
   - Esperado: tasks.md "Fase: Guards, sidebar e botão Sair" pede `data-page` apenas em `index.html` e `extrato.html` (para o roteamento Home/Extrato em `app.js`). Login não consome `app.js` nem precisa do atributo.
   - Encontrado: atributo presente também em `login.html`, sem consumidor.
   - Fonte: `tasks.md` "Fase: Guards, sidebar e botão Sair em Home/Extrato".
   - Ação: remover `data-page="login"`. Inócuo, mas é dívida silenciosa.

2. **[BAIXO][EXCESSO] `void cpf; void page;` em `frontend/assets/app.js:25-26`**.
   - Esperado: implementação mínima da fase de F2 (importar `auth.js`, ler CPF, montar handler de Sair). Variáveis serão consumidas em F3/F4.
   - Encontrado: duas linhas `void` apenas para silenciar uso. JS não emite warning de variável não usada em runtime; o trecho não tem efeito.
   - Fonte: princípios — sem código especulativo / sem placeholder.
   - Ação: remover as duas linhas. As variáveis `cpf`/`page` podem permanecer declaradas para serem consumidas em F3/F4, ou serem reintroduzidas quando F3 começar.

🔒 Q&S
- Sem path traversal, XSS ou CORS aplicáveis (feature 100% client-side, sem renderização dinâmica de input — `textContent` é usado para a mensagem de erro).
- `sessionStorage` para mock é coerente com ADR 0004; limites já documentados no próprio ADR (substituição obrigatória se entrar IdP real).
- `<p role="alert" aria-live="polite">` para erro inline é apropriado.

📋 Veredito: **APROVADA com ressalvas** — item ALTO corrigido (`novalidate` removido em `frontend/login.html`). Itens 1 e 2 (BAIXO) permanecem em aberto e, pela régua do lab, podem ser ignorados.
