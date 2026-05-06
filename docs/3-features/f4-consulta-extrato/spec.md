# Especificação de Funcionalidade: Consulta Extrato do Investidor

**Criado em**: 2026-05-04  
**Status**: Aprovado

## Resumo Executivo

- **Objetivo**: Permitir que o investidor autenticado consulte todas as movimentações disponíveis no snapshot, agrupadas por data
- **Usuário principal**: Investidor pessoa física
- **Valor entregue**: Substitui a saída textual de movimentações do legado por uma listagem web legível, agrupada por data e com badges de natureza
- **Escopo**: Endpoint `GET /api/extrato/{cpf}` (sem query params) + tela Extrato consumindo esse endpoint, com CPF lido da sessão
- **Critério de sucesso principal**: Dado um CPF válido, a tela exibe todas as movimentações do snapshot agrupadas por data com formatação correta

## Não-Escopo *(obrigatório)*

- **Filtro por período (`dataInicio`/`dataFim`)** — Esta release exibe o extrato completo do snapshot. Filtro por período entrará quando a integração com sistemas internos definitivos expuser volumes reais.
- **Paginação** — O snapshot de homologação tem volume baixo; paginação será introduzida junto com filtro por período.
- **Exportação (CSV/PDF)** — Mencionado no plano como evolução futura, fora do MVP.
- **Filtro por tipo de movimentação** — Apenas listagem completa no MVP.
- **Ordenação customizável pelo usuário** — Lista vem ordenada por data decrescente do backend.
- **Edição ou exclusão de movimentações** — Apenas leitura.

## Referência Visual (fonte de verdade)

O print abaixo define o **layout pretendido** do Extrato. Quando texto e print divergirem, o print vence (registre a divergência e atualize esta seção). O `sdd-implementer` DEVE inspecionar estes arquivos antes de gerar HTML/CSS; o `sdd-reviewer` usa-os como base de comparação visual.

| Bloco | Print |
|-------|-------|
| Tela de Extrato (cabeçalho, agrupamento por data, colunas, badges) | [`UX/extrato.png`](../../architecture/UX/extrato.png) |
| Sidebar pós-login (compartilhada com F2/F3) | [`UX/menu.png`](../../architecture/UX/menu.png) |

### Design system (obrigatório)

- **Cores, tipografia, spacing, raios:** consumir somente os tokens declarados em [`UX/tokens.md`](../../architecture/UX/tokens.md). Não redeclarar `color:`, `font-family:`, `font-size:` literais.
- **Componentes:** usar as classes catalogadas em [`UX/components.md`](../../architecture/UX/components.md) (`.app`, `.sidebar`, `.main`, `.table`, `.badge--entrada`, `.badge--saida`, etc.). Componente não existe? Registre-o em `components.md` antes de codar.
- **CSS da feature** restringe-se a layout local não coberto pelo catálogo (ex.: agrupamento por data), sempre via `var(--token)`.

## Suposições

- O snapshot de homologação em `data/<cpf>/extrato.json` contém movimentações para os 3 CPFs.
- O backend é o mesmo serviço FastAPI da feature `consulta-home`.
- O usuário já está autenticado via login mock ([F2](../f2-login-mock/spec.md)); o CPF é lido da sessão (`auth.getCpf()`), não de querystring nem de input.

## Cenários de Usuário & Testes *(obrigatório)*

### História de Usuário 1 — Consultar Extrato completo (Prioridade: P1)

Como investidor, quero ver todas as minhas movimentações para acompanhar o que entrou/saiu da minha carteira.

**Por que esta prioridade**: É o coração da feature. Sem isso, a tela não tem propósito.

**Teste Independente**: Logar com CPF `11111111111`, abrir `extrato.html` (via item **Extratos** da sidebar) e verificar a lista renderizada com todas as movimentações do snapshot, agrupadas por data.

**Cenários de Aceitação**:

1. **Dado** que estou logado com CPF `11111111111` e abri a tela de Extrato, **Quando** a tela carrega, **Então** vejo todas as movimentações do snapshot com colunas: **Movimentação**, **Produto**, **Instituição**, **Quantidade**, **Preço Unitário**, **Valor Total** e badge de natureza (`ENTRADA`/`SAIDA`).
2. **Dado** que a lista está exibida, **Quando** as movimentações têm a mesma data, **Então** elas aparecem agrupadas sob um cabeçalho com a data por extenso em maiúsculas (`23 DE ABRIL DE 2026`); as datas mais recentes vêm primeiro.

---

### História de Usuário 2 — CPF sem movimentações (Prioridade: P2)

Como investidor, quero entender que não há movimentações no snapshot em vez de ficar com uma tela em branco.

**Por que esta prioridade**: Caso real e barato de tratar. Evita interpretação errada de bug.

**Teste Independente**: Logar com um CPF cujo `extrato.json` esteja vazio.

**Cenários de Aceitação**:

1. **Dado** que abri a tela de Extrato logado com um CPF sem movimentações, **Quando** o backend retorna lista vazia, **Então** vejo a mensagem "Nenhuma movimentação encontrada".

---

### História de Usuário 3 — Voltar para a Home (Prioridade: P2)

Como investidor, quero voltar para a Home sem perder a sessão.

**Por que esta prioridade**: Fecha o ciclo de navegação entre as duas telas autenticadas.

**Teste Independente**: Clicar no item **Início** da sidebar e verificar que a Home abre com o mesmo perfil logado.

**Cenários de Aceitação**:

1. **Dado** que estou em `extrato.html` logado com `22222222222`, **Quando** clico em **Início** na sidebar, **Então** sou levado a `index.html` e a Home carrega automaticamente o perfil `22222222222` (sessão preservada); o item **Início** passa a ficar destacado como ativo na sidebar.

---

### História de Usuário 4 — Sair a partir do Extrato (Prioridade: P1)

Como usuário de homologação, quero alternar entre perfis também a partir da tela de Extrato, sem ter que voltar para a Home antes.

**Por que esta prioridade**: Habilita teste fluido com múltiplos CPFs.

**Teste Independente**: Clicar em **Sair** no cabeçalho do Extrato.

**Cenários de Aceitação**:

1. **Dado** que estou no Extrato, **Quando** clico em **Sair**, **Então** sou levado para `login.html` e a sessão é limpa (acessar `extrato.html` diretamente redireciona de volta ao login).

---

### Casos Extremos

- **Acesso a `extrato.html` sem sessão**: redireciona para `login.html` (guard fornecido por F2 via `requireAuth()`).
- **CPF da sessão ausente do snapshot** (ex.: `99999999999`): exibir "CPF não encontrado" sem quebrar a tela; sidebar e botão **Sair** continuam acessíveis.

## Requisitos *(obrigatório)*

### Requisitos Funcionais

- **RF-001**: O sistema DEVE expor `GET /api/extrato/{cpf}` (sem query params) retornando o payload definido em `docs/architecture/plan.md`.
- **RF-002**: O sistema DEVE retornar `404` com `{ "erro": "CPF não encontrado", "cpf": "<cpf>" }` para CPFs ausentes.
- **RF-003**: Quando não houver movimentações, o backend DEVE retornar `200` com `movimentacoes: []`.
- **RF-004**: A tela DEVE conter sidebar com itens **Início** e **Extratos** (este último destacado como ativo), título **Extratos** e botão **Sair** no canto superior direito. **Não** há inputs de data, botão **Filtrar**, botão **Voltar para Home** inline nem indicação do nome do investidor logado (a navegação para a Home ocorre pelo item **Início** da sidebar).
- **RF-005**: Movimentações DEVEM ser agrupadas visualmente por data (cabeçalho de seção por dia, em ordem decrescente), usando o campo `dataExtenso` (formato `D DE MES DE AAAA` em maiúsculas, ex.: `23 DE ABRIL DE 2026`) já entregue pelo backend.
- **RF-006**: Cada movimentação DEVE exibir, nesta ordem de colunas: **Movimentação** (rótulo do `tipo`), **Produto**, **Instituição**, **Quantidade**, **Preço Unitário** (BRL), **Valor Total** (BRL) e badge da natureza.
- **RF-007**: A natureza `ENTRADA` DEVE usar badge verde (`.badge--entrada`); `SAIDA`, badge vermelho (`.badge--saida`).
- **RF-008**: A UI DEVE ler o CPF de `auth.getCpf()` (sessão do login mock) ao carregar a página; se não houver sessão, redirecionar para `login.html` via `requireAuth()`.
- **RF-009**: O botão **Sair** DEVE executar `auth.clearCpf()` e redirecionar para `login.html`.
- **RF-010**: O item **Início** da sidebar DEVE navegar para `index.html` (sessão preservada — a Home lê o mesmo CPF).
- **RF-011**: A UI **não** deve formatar datas, somar valores nem agrupar movimentações por chave calculada — datas saem prontas em `dataExtenso` e o agrupamento usa essa string como chave (princípio do snapshot pré-agregado descrito em [`plan.md` §4.3](../../architecture/plan.md)). Exceção: formatação de moeda BRL.

### Entidades-Chave

- **ExtratoInvestidor**: `cpf`, `nome`, `referencia`, `movimentacoes` (lista).
- **MovimentacaoExtrato**: `data` (ISO `YYYY-MM-DD`), `dataExtenso` (`D DE MES DE AAAA` em maiúsculas, já formatado pelo backend), `tipo` (rótulo livre exibido na coluna **Movimentação** — ex.: `Rendimento`, `APLICAÇÃO`, `RESGATE`, `COMPRA`, `VENDA`), `produto` (string com ticker + nome longo), `instituicao`, `quantidade`, `precoUnitario`, `valorTotal` (sempre positivo), `natureza` (`ENTRADA` | `SAIDA`).
- **InvestorRepository** (porta): F4 **acrescenta** o método abstrato `get_extrato(cpf)`. F3 já declarou `get_home`; após F4 a porta expõe `get_home` + `get_extrato`. O adapter `JsonInvestorRepository` ganha a implementação correspondente.

## Critérios de Aceite *(obrigatório)*

A feature é considerada **concluída** quando todos os itens abaixo são verdadeiros. O agent `sdd-implementer` executa contra esta lista; o `sdd-reviewer` valida.

### Funcional (comportamento observável)

| ID | Cenário | Input | Output Esperado |
|----|---------|-------|-----------------|
| CA-F-001 | CPF válido com movimentações | `GET /api/extrato/11111111111` | `200` com lista completa de movimentações do snapshot, ordenada por data decrescente |
| CA-F-002 | CPF válido sem movimentações | `GET /api/extrato/<cpf-sem-movs>` | `200` com `movimentacoes: []` |
| CA-F-003 | CPF inexistente | `GET /api/extrato/99999999999` | `404` com `{ "erro": "CPF não encontrado", "cpf": "99999999999" }` |
| CA-F-004 | UI agrupa por data | Resposta com 2 movimentações em `2026-04-23` | UI mostra um cabeçalho `23 DE ABRIL DE 2026` único com as 2 movimentações abaixo |
| CA-F-005 | Badge de natureza | Movimentação com `natureza: "ENTRADA"` | UI exibe badge verde "ENTRADA" |
| CA-F-006 | CPF preservado pela sessão | Logar com `22222222222`, abrir `extrato.html` | Tela carrega já com CPF `22222222222` aplicado, sem necessidade de filtro/input |
| CA-F-007 | Lista vazia | Backend retorna `movimentacoes: []` | UI exibe "Nenhuma movimentação encontrada" |
| CA-F-008 | Acesso sem sessão | Abrir `extrato.html` sem login | Redireciona para `login.html` (via `requireAuth`) |
| CA-F-009 | Botão Sair | Click em **Sair** no cabeçalho do Extrato | Sessão limpa; redireciona para `login.html` |
| CA-F-010 | Voltar para Home pela sidebar | Click em **Início** na sidebar | Abre `index.html`; Home carrega o mesmo CPF da sessão; item **Início** vira o ativo |

### Não-funcional / qualidade observável

- [ ] Tempo de carregamento do Extrato inferior a **1 segundo** em ambiente local.
- [ ] Todas as colunas obrigatórias (RF-006) presentes na renderização.
- [ ] Os 3 CPFs do snapshot produzem listas visualmente distintas (perfis diferentes do envisioning).
- [ ] `GET /api/extrato/{cpf}` documentado no Swagger gerado pelo FastAPI.
- [ ] `uvicorn app.main:app` sobe sem erro; Extrato carrega em `:8080` sem erro de console.

### Processo, escopo e arquitetura

- [ ] Todas as tasks de [`tasks.md`](tasks.md) marcadas `[x]`.
- [ ] **RF-001 a RF-011** implementados.
- [ ] Contrato de `GET /api/extrato/{cpf}` bate exatamente com [plan.md §4.3](../../architecture/plan.md) (campos, `dataExtenso`, ordenação decrescente).
- [ ] Porta `InvestorRepository` cresceu de forma incremental: F3 entregou `get_home`; F4 acrescentou `get_extrato`. Adapter `JsonInvestorRepository` agora implementa ambos. ([ADR 0002](../../architecture/decisions/0002-persistencia-dados.md))
- [ ] Princípio do snapshot pré-agregado respeitado: front NÃO formata datas nem soma valores (RF-011); agrupamento usa `dataExtenso` como chave literal.
- [ ] Layout entregue é **visualmente aderente** ao print da seção *Referência Visual* (cabeçalhos de data, ordem das colunas, badges de natureza).
- [ ] CSS da feature **não redeclara** cores, fontes ou espaçamentos: tudo vem de [`UX/tokens.md`](../../architecture/UX/tokens.md) via `var(--token)`. Classes utilizadas pertencem ao catálogo de [`UX/components.md`](../../architecture/UX/components.md).
- [ ] Itens de **Não-Escopo** NÃO foram implementados.
- [ ] Sem `TODO`/`FIXME` ou código morto.
