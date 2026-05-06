# Tasks: Login Mockado

**Feature**: `f2-login-mock`
**Spec**: [spec.md](spec.md)
**Depende de**: [`f1-scaffolding-projeto`](../f1-scaffolding-projeto/spec.md) (esqueleto frontend e `auth.js` utilitário)
**ADRs**: [0004 — Login Mockado](../../architecture/decisions/0004-login-mockado.md)

> Marque `[P]` em tarefas que podem ser feitas em paralelo (independentes entre si).
> O utilitário `auth.js` (com `setCpf`/`getCpf`/`clearCpf`/`requireAuth`) **já está pronto** — entregue em F1. Esta feature foca em UI de login, guard nas páginas e botão Sair.

## Fase: Tela de Login

- [ ] **Substituir** o esqueleto de `frontend/login.html` (criado em F1) pelo conteúdo completo:
    - [ ] `<head>` com viewport, `<link rel="stylesheet" href="assets/styles.css">`
    - [ ] Título **Acessar a Área do Investidor** acima do formulário (RF-001b / CA-F-001)
    - [ ] `<form>` contendo: input CPF (`type="text"`, `required`, `maxlength="14"`), input senha (`type="password"`, `required`), botão **Entrar**
    - [ ] Aviso visível (RF-002): *"Login simulado para homologação — qualquer senha é aceita"*
    - [ ] Área para mensagem inline de erro (CA-F-004)
    - [ ] `<script type="module" src="assets/login.js"></script>` — **`type="module"` é obrigatório** (consome `auth.js` via `import`)
- [ ] Criar `frontend/assets/login.js` (módulo ES):
    - [ ] Importar `setCpf` de `./auth.js`
    - [ ] Listener de `submit`: `event.preventDefault()`, normalizar CPF (`replace(/\D/g, '')`), validar 11 dígitos numéricos
    - [ ] Em caso inválido: exibir mensagem inline "CPF inválido"; **não persistir**; permanecer na tela (CA-F-004)
    - [ ] Em caso válido: `setCpf(cpfNormalizado)` e `window.location.href = 'index.html'` (CA-F-002, CA-F-003)
- [ ] [P] Verificar que [`UX/components.md`](../../architecture/UX/components.md) já cobre o form de login (`.field`, `.btn`) — a tela de login deve ser **composição** dessas classes. Se faltar algum componente, **registre primeiro** em `components.md` + `styles.css` em `docs/architecture/UX/` (e re-copie para `frontend/assets/styles.css`). Não redeclarar cores/fontes/spacing.

## Fase: Guards, sidebar e botão Sair em Home/Extrato

- [ ] Estender `frontend/assets/app.js` (já é módulo ES desde F1):
    - [ ] Importar `requireAuth`, `getCpf`, `clearCpf` de `./auth.js`
    - [ ] Chamar `requireAuth()` no início do bootstrap (antes de qualquer chamada de API) (RF-007 / CA-F-006 / CA-F-007)
    - [ ] Ler CPF via `getCpf()` (sem querystring; sem input)
    - [ ] Anexar handler ao botão **Sair**: `clearCpf()` + `window.location.href = 'login.html'` (CA-F-008, CA-F-009)
    - [ ] Detectar a página ativa (Home vs Extrato) por `document.body.dataset.page` ou pelo nome do arquivo, para decidir qual lógica rodar — a renderização de cada tela vem em F3/F4
- [ ] Estender `frontend/index.html`:
    - [ ] Adicionar atributo `data-page="home"` no `<body>` (ou convenção equivalente)
    - [ ] Adicionar shell de navegação pós-login: sidebar com itens **Início** (ativo) e **Extratos** (link para `extrato.html`) (RF-010 / CA-F-011)
    - [ ] Adicionar botão **Sair** no canto superior direito do cabeçalho
- [ ] Estender `frontend/extrato.html`:
    - [ ] Adicionar atributo `data-page="extrato"` no `<body>` (ou convenção equivalente)
    - [ ] Adicionar shell de navegação pós-login: sidebar com itens **Início** (link para `index.html`) e **Extratos** (ativo) (RF-010 / CA-F-012)
    - [ ] Adicionar botão **Sair** no canto superior direito do cabeçalho

## Fase: Validação contra a Spec

- [ ] Rodar cenários CA-F-001 a CA-F-012 conforme [spec.md → Critérios de Aceite](spec.md#5-critérios-de-aceite)
- [ ] Validar checklist Não-funcional/Qualidade da spec (3 cliques para trocar perfil; sem chamadas de API no login)
- [ ] Verificar que após **Sair** + voltar pelo botão do navegador, o guard redireciona para `login.html` (CA-F-009)

## Fase: Critérios de Aceite

- [ ] Validar checklist completo de [Critérios de Aceite da feature](spec.md#5-critérios-de-aceite) (Funcional + Não-funcional + Processo/Arquitetura).
