# Spec: Login Mockado

> **Feature**: `f2-login-mock`
> **Status:** Em planejamento
> **Prioridade:** P0 (porta de entrada)
> **Última atualização:** 2026-05-05

---

## 1. Contexto

Para que o time de produto e usuários de homologação consigam alternar rapidamente entre os 3 perfis sintéticos (`11111111111`, `22222222222`, `33333333333`) e o portal tenha o mesmo "shape" de um produto autenticado real, esta release introduz um **login mockado 100% frontend**.

Decisão registrada em [ADR 0004 — Login Mockado](../../architecture/decisions/0004-login-mockado.md).

Esta feature **não** entrega regra de negócio nova; entrega a **porta de entrada autenticada** que F3 (Home) e F4 (Extrato) consomem para obter o CPF do investidor logado.

---

## 2. Objetivo

Entregar uma tela de login que aceita CPF + senha (qualquer), persiste o CPF em `sessionStorage`, redireciona para a Home, e disponibiliza um utilitário (`auth.js`) que Home e Extrato usam para ler o CPF logado e implementar **botão Sair**.

---

## 3. Escopo

**Inclui:**

- Página `frontend/login.html` com form (CPF + senha + botão Entrar) e aviso visível de mock.
- Script `frontend/assets/login.js` com handler de submit (normaliza CPF, valida 11 dígitos, persiste em sessão e redireciona).
- Utilitário `frontend/assets/auth.js` com funções: `setCpf`, `getCpf`, `clearCpf`, `requireAuth`.
- Ajuste em `index.html` e `extrato.html`: aplicar `requireAuth()` no carregamento (redireciona para login se não houver sessão), incluir **shell de navegação pós-login** (sidebar com itens **Início** e **Extratos**, com item ativo destacado conforme a tela atual) e expor botão **Sair** no cabeçalho.

**Não inclui:**

- Endpoint de login no backend.
- Validação de senha (qualquer valor não vazio é aceito).
- Validação de dígito verificador de CPF (apenas regra "11 dígitos após normalizar").
- Integração com IdP (Entra ID/OAuth) — ver ADR 0004.
- Persistência entre abas/navegadores — `sessionStorage` zera ao fechar a aba (intencional).

---

## 3.1 Referência Visual (fonte de verdade)

Os prints abaixo definem o **layout pretendido**. Quando texto e print divergirem, o print vence (descreva a divergência e atualize esta seção). O `sdd-implementer` DEVE inspecionar estes arquivos antes de gerar HTML/CSS; o `sdd-reviewer` usa-os como base de comparação visual.

| Tela | Print |
|------|-------|
| Login (form + título + aviso de mock) | [`UX/login.png`](../../architecture/UX/login.png) |
| Sidebar pós-login (itens **Início** e **Extratos**) | [`UX/menu.png`](../../architecture/UX/menu.png) |

### Design system (obrigatório)

- **Cores, tipografia, spacing, raios:** consumir somente os tokens declarados em [`UX/tokens.md`](../../architecture/UX/tokens.md). Não redeclarar `color:`, `font-family:`, `font-size:` literais.
- **Componentes:** usar as classes catalogadas em [`UX/components.md`](../../architecture/UX/components.md) (`.app`, `.sidebar`, `.main`, `.card`, `.field`, `.btn`, `.table`, `.badge`, etc.). Componente não existe? Registre-o em `components.md` antes de codar.
- **CSS da feature** restringe-se a layout local não coberto pelo catálogo (ex.: posicionamento específico desta tela), sempre via `var(--token)`.

## 4. Requisitos Funcionais

- **RF-001:** A página `login.html` DEVE exibir um formulário com campo CPF, campo senha e botão **Entrar**.
- **RF-001b:** A página `login.html` DEVE exibir o título **Acessar a Área do Investidor** acima do formulário.
- **RF-002:** A página `login.html` DEVE exibir um aviso visível: *"Login simulado para homologação — qualquer senha é aceita"*.
- **RF-003:** Ao submeter, o sistema DEVE normalizar o CPF (remover pontos e traços) e validar que resulta em exatamente 11 dígitos numéricos. Caso contrário, exibir mensagem inline "CPF inválido" e não prosseguir.
- **RF-004:** A senha DEVE ser obrigatória (não vazia), mas seu valor é ignorado (qualquer valor é aceito).
- **RF-005:** Em sucesso, o sistema DEVE persistir o CPF normalizado em `sessionStorage` (chave `cpf`) e redirecionar para `index.html`.
- **RF-006:** O utilitário `auth.js` DEVE expor as funções: `setCpf(cpf)`, `getCpf()`, `clearCpf()` e `requireAuth()` (esta última redireciona para `login.html` se `getCpf()` retornar valor falsy).
- **RF-007:** As páginas `index.html` e `extrato.html` DEVEM chamar `requireAuth()` no carregamento, antes de qualquer chamada de API.
- **RF-008:** As páginas `index.html` e `extrato.html` DEVEM exibir um botão **Sair** no cabeçalho que executa `clearCpf()` e redireciona para `login.html`.
- **RF-009:** Após sair, ao tentar acessar `index.html` ou `extrato.html` diretamente pela URL, o usuário DEVE ser redirecionado para `login.html`.
- **RF-010:** As páginas `index.html` e `extrato.html` DEVEM apresentar uma sidebar fixa de navegação com os itens **Início** (rota `index.html`) e **Extratos** (rota `extrato.html`), com o item correspondente à tela atual destacado como ativo. A navegação entre Home e Extrato ocorre exclusivamente por essa sidebar (sem botões "Ver Extrato" / "Voltar para Home" inline).

---

## 5. Critérios de Aceite

A feature é considerada **concluída** quando todos os itens abaixo são verdadeiros. O agent `sdd-implementer` executa contra esta lista; o `sdd-reviewer` valida.

### 5.1 Funcional (comportamento observável)

| ID | Descrição | Esperado |
|----|-----------|----------|
| **CA-F-001** | Acesso a `http://localhost:8080/login.html` | Form carrega com título **Acessar a Área do Investidor**, campos CPF/senha, botão Entrar e aviso de mock visível |
| **CA-F-002** | Submit com CPF `11111111111` e senha qualquer | `sessionStorage.cpf = "11111111111"` e navegação para `index.html` |
| **CA-F-003** | Submit com CPF formatado `111.111.111-11` | Normaliza para `11111111111`, persiste e redireciona |
| **CA-F-004** | Submit com CPF `123` (curto) | Mensagem inline "CPF inválido"; nenhuma persistência; permanece na tela |
| **CA-F-005** | Submit com senha vazia | Validação HTML5 nativa impede submit |
| **CA-F-006** | Acesso direto a `index.html` sem sessão | Redireciona para `login.html` |
| **CA-F-007** | Acesso direto a `extrato.html` sem sessão | Redireciona para `login.html` |
| **CA-F-008** | Click em **Sair** na Home | `sessionStorage.cpf` limpo; navegação para `login.html` |
| **CA-F-009** | Após sair, voltar pelo botão do navegador para Home | Guard redireciona novamente para `login.html` |
| **CA-F-010** | Login com `22222222222`, sair, login com `33333333333` | Cada login resulta em sessão isolada; Home seguinte mostra perfil correto |
| **CA-F-011** | Sidebar em `index.html` | Item **Início** destacado como ativo; item **Extratos** apenas link |
| **CA-F-012** | Sidebar em `extrato.html` | Item **Extratos** destacado como ativo; item **Início** apenas link |

### 5.2 Não-funcional / qualidade observável

- [ ] Trocar de perfil leva no máximo 3 cliques (Sair → CPF novo → Entrar).
- [ ] Nenhuma chamada de API ocorre na página de login (validar via DevTools → Network).
- [ ] Substituir login mock por autenticação real exigiria mudar apenas `login.html`/`login.js` e a fonte de leitura do CPF em `auth.js` — Home e Extrato permanecem intactas.

### 5.3 Processo, escopo e arquitetura

- [ ] Todas as tasks de [`tasks.md`](tasks.md) marcadas `[x]`.
- [ ] **RF-001, RF-001b e RF-002 a RF-010** implementados.
- [ ] [ADR 0004](../../architecture/decisions/0004-login-mockado.md) respeitado: login 100% no frontend, sem chamada de API.
- [ ] `auth.js` expõe exatamente `setCpf`/`getCpf`/`clearCpf`/`requireAuth` e usa `sessionStorage` (chave `cpf`).
- [ ] `index.html`/`extrato.html` chamam `requireAuth()` antes de qualquer outra lógica.
- [ ] Layout entregue é **visualmente aderente** aos prints de §3.1 (proporções, hierarquia, posicionamento de elementos).
- [ ] CSS da feature **não redeclara** cores, fontes ou espaçamentos: tudo vem de [`UX/tokens.md`](../../architecture/UX/tokens.md) via `var(--token)`. Classes utilizadas pertencem ao catálogo de [`UX/components.md`](../../architecture/UX/components.md).
- [ ] Itens de **§6 — Não-Escopo** NÃO foram implementados (sem auth real, sem validação de DV de CPF, sem endpoint de login).
- [ ] Sem `TODO`/`FIXME` ou código morto.

---

## 6. Não-Escopo Explícito

- Autenticação real (OAuth, Entra ID, B2C).
- Validação de dígito verificador de CPF.
- Política de senha, recuperação de senha, lockout.
- Persistência cross-aba ou cross-navegador.
- Endpoint backend de login.

---

## Referências

- [ADR 0004 — Login Mockado](../../architecture/decisions/0004-login-mockado.md)
- [Plano de Arquitetura](../../architecture/plan.md)
- [Kickoff](../../2-kickoff/modernizacao-jornada-investidor.md)
