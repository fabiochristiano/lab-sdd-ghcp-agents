# ADR 0004 — Login Mockado (sem backend de autenticação)

**Data:** 2026-05-05
**Status:** Aceita

## Contexto

A primeira release da modernização da jornada do investidor precisa que o time de produto e usuários de homologação consigam **alternar rapidamente entre os 3 perfis sintéticos** (`11111111111`, `22222222222`, `33333333333`) para validar Home e Extrato.

Duas alternativas foram consideradas:

1. **Home com input de CPF aberto** (proposta original): a Home pede o CPF, sem qualquer noção de sessão.
2. **Login mockado 100% frontend**: uma página `/login.html` recebe CPF + senha (qualquer), guarda o CPF na sessão do navegador e redireciona para a Home.

Autenticação real (OAuth/Entra ID/B2C) permanece **fora do escopo desta release** (declarado no envisioning).

## Decisão

Adotar **login mockado 100% frontend** como porta de entrada da aplicação.

- Página `frontend/login.html` exibe form com CPF (obrigatório, 11 dígitos numéricos após normalização) e senha (qualquer valor não vazio).
- Aceitação 100% client-side: nenhuma validação contra backend, nenhuma chamada de API.
- O CPF é persistido em `sessionStorage` (chave `cpf`) e usado pelas demais páginas como identificador do investidor logado.
- Home (`index.html`) e Extrato (`extrato.html`) têm um **guard** simples: se `sessionStorage.cpf` estiver ausente, redirecionam para `login.html`.
- Cabeçalho das páginas autenticadas exibe **botão Sair**, que limpa `sessionStorage` e redireciona para `login.html`.
- Aviso visível na tela de login: *"Login simulado para homologação — qualquer senha é aceita"*.

A tela de login NÃO valida dígito verificador de CPF; aplica apenas a regra "11 dígitos após remover pontuação", consistente com a base sintética.

## Consequências

### Positivas

- Reproduz visualmente o fluxo real de um portal autenticado, sem custo de implementar OAuth.
- Trocar de perfil em homologação fica trivial (Sair → Login com outro CPF).
- O backend permanece sem responsabilidade de autenticação — endpoints continuam aceitando o CPF como path parameter (ver [ADR 0001](0001-stack-backend.md), [ADR 0002](0002-persistencia-dados.md)).
- A substituição futura por autenticação real é cirúrgica: troca-se `login.html` + `auth.js` por integração com IdP; Home/Extrato continuam lendo o CPF da mesma fonte (token decodificado em vez de `sessionStorage`).

### Negativas

- Risco didático: leitor desavisado pode interpretar o login como "autenticação real". Mitigado pelo aviso na tela e por este ADR.
- `sessionStorage` é acessível por qualquer JS no mesmo origin — irrelevante para mock, mas precisa ser explicitamente substituído quando entrar autenticação real (token só em memória ou cookie `HttpOnly`).
- Adiciona uma página e um arquivo utilitário (`auth.js`) ao frontend. Custo baixo; ganha-se separação de responsabilidades.

## Alternativas Consideradas e Descartadas

- **Sem login, CPF na Home**: simples, mas menos próximo do produto real e fragiliza o argumento da modernização.
- **Login real com OAuth/Entra ID**: fora do escopo declarado da release.
- **Login mockado no backend** (endpoint `/api/login` que apenas ecoa o CPF): introduz responsabilidade que será descartada quando entrar IdP real; não agrega valor.

## Limites Explícitos

- Login mock NÃO é autenticação. Qualquer valor de senha é aceito. Nenhum dado sensível trafega.
- Login mock NÃO autoriza nada no backend. Os endpoints continuam abertos a qualquer CPF do snapshot — coerente com release de homologação local.
- Substituição por autenticação real exigirá novo ADR.
