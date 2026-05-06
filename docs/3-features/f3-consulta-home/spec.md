# Especificação de Funcionalidade: Consulta Home do Investidor

**Criado em**: 2026-05-04
**Status**: Aprovado

## Resumo Executivo

- **Objetivo**: Permitir que um investidor autenticado (login mock) visualize sua visão consolidada (patrimônio, crescimento, carteira, evolução, proventos)
- **Usuário principal**: Investidor pessoa física
- **Valor entregue**: Substitui a saída textual do legado por uma experiência web com contratos explícitos
- **Escopo**: Endpoint `GET /api/home/{cpf}` + tela Home consumindo esse endpoint, com CPF lido da sessão (login mock — ver [F2](../f2-login-mock/spec.md))
- **Critério de sucesso principal**: Dado um CPF válido presente no snapshot de homologação, a tela Home exibe todos os blocos de informação corretamente formatados

## Não-Escopo *(obrigatório)*

- **Autenticação real** — Esta release usa login mockado 100% frontend ([ADR 0004](../../architecture/decisions/0004-login-mockado.md)). Autenticação real será tratada em release subsequente.
- **Input de CPF na Home** — O CPF vem da sessão (login). Trocar de CPF requer **Sair** → logar com outro CPF. Ver [F2 — Login Mockado](../f2-login-mock/spec.md).
- **Persistência de histórico de consultas** — Não há memória entre buscas.
- **Edição de dados** — Apenas leitura.
- **CPFs reais ou validação de dígito verificador** — O snapshot de homologação usa CPFs sintéticos repetitivos (`11111111111` etc.). Validação completa virá com a integração aos sistemas internos definitivos.
- **Recomendação ou suitability** — Apenas exibição.
- **Responsividade mobile-first** — Esta release prioriza desktop.

## Referência Visual (fonte de verdade)

Os prints abaixo definem o **layout pretendido** da Home. Quando texto e print divergirem, o print vence (registre a divergência e atualize esta seção). O `sdd-implementer` DEVE inspecionar estes arquivos antes de gerar HTML/CSS; o `sdd-reviewer` usa-os como base de comparação visual.

| Bloco | Print |
|-------|-------|
| Banner duplo + card de patrimônio total | [`UX/home-total.png`](../../architecture/UX/home-total.png) |
| Cabeçalho + card **Minha Carteira** (donut + tabela) | [`UX/home-cabecalho-minha-carteira.png`](../../architecture/UX/home-cabecalho-minha-carteira.png) |
| Gráfico **Evolução Patrimonial** com painel lateral de meses | [`UX/home-evolucao-patrimonial.png`](../../architecture/UX/home-evolucao-patrimonial.png) |
| Sidebar pós-login (compartilhada com F2) | [`UX/menu.png`](../../architecture/UX/menu.png) |

### Design system (obrigatório)

- **Cores, tipografia, spacing, raios:** consumir somente os tokens declarados em [`UX/tokens.md`](../../architecture/UX/tokens.md). Não redeclarar `color:`, `font-family:`, `font-size:` literais.
- **Componentes:** usar as classes catalogadas em [`UX/components.md`](../../architecture/UX/components.md) (`.app`, `.sidebar`, `.main`, `.card`, `.card--banner-primary`, `.card--total`, etc.). Componente não existe? Registre-o em `components.md` antes de codar.
- **CSS da feature** restringe-se a layout local não coberto pelo catálogo (ex.: grid específico do donut + legenda), sempre via `var(--token)`.
- **Cores em JS (Chart.js):** ler via `getComputedStyle(document.documentElement).getPropertyValue('--color-primary')` e similares; não hardcodar hex no JS.

## Suposições

- O snapshot de homologação em `data/<cpf>/home.json` e `data/<cpf>/extrato.json` está populado com os 3 perfis antes do início da implementação.
- Em homologação, backend e frontend rodam em `localhost` (portas 8000 e 8080).
- O time de desenvolvimento tem acesso ao GitHub Copilot habilitado para acelerar a implementação a partir das specs.

## Cenários de Usuário & Testes *(obrigatório)*

### História de Usuário 1 — Consultar Home após login (Prioridade: P1)

Como investidor, ao entrar no portal quero visualizar imediatamente minha posição consolidada para entender meu patrimônio sem etapas adicionais.

**Por que esta prioridade**: É a porta de entrada do investidor no portal e o caso de uso de maior valor visual da release. Sem isso, a release não cumpre seu objetivo principal.

**Teste Independente**: Pode ser totalmente testado abrindo `http://localhost:8080/login.html`, autenticando com CPF `11111111111` e qualquer senha; a Home deve carregar automaticamente com todos os blocos populados.

**Cenários de Aceitação**:

1. **Dado** que fiz login com CPF `11111111111`, **Quando** a Home carrega, **Então** vejo, sem precisar digitar CPF: sidebar com itens **Início** (ativo) e **Extratos**; botão **Sair** no canto superior direito; banner duplo (crescimento patrimonial dos últimos 30 dias + proventos recebidos nos últimos 90 dias) com card de patrimônio total à direita; card **Minha Carteira** com pelo menos 2 classes (donut + tabela classe/valor/percentual); gráfico **Evolução Patrimonial** com painel lateral listando os 12 meses disponíveis em ordem decrescente.
2. **Dado** que vejo a Home preenchida, **Quando** clico em **Sair**, faço login com CPF `33333333333` e a Home carrega, **Então** todos os blocos refletem o novo perfil.

---

### História de Usuário 2 — Tratar CPF inexistente no snapshot (Prioridade: P1)

Como investidor, quero receber uma mensagem clara quando o CPF da minha sessão não tiver dados no snapshot, para entender que o problema é de cadastro e não da aplicação.

**Por que esta prioridade**: Caso possível em homologação (login com CPF não presente nos 3 perfis sintéticos) e valida que o contrato `404` da API Spec está honrado.

**Teste Independente**: Logar com `99999999999` e verificar tratamento na Home.

**Cenários de Aceitação**:

1. **Dado** que fiz login com `99999999999`, **Quando** a Home carrega, **Então** vejo a mensagem "CPF não encontrado" e os blocos de dados não são exibidos; o botão **Sair** continua acessível.
2. **Dado** que vi a mensagem de CPF não encontrado, **Quando** clico em **Sair** e logo com CPF válido, **Então** a Home carrega normalmente.

---

### História de Usuário 3 — Navegar para Extrato (Prioridade: P2)

Como investidor, quero, a partir da Home, ir para a tela de Extrato sem informar CPF novamente.

**Por que esta prioridade**: Liga as duas features de negócio da release.

**Teste Independente**: Após a Home carregar, clicar no item **Extratos** da sidebar e verificar que a tela de extrato abre com o CPF da sessão.

**Cenários de Aceitação**:

1. **Dado** que estou na Home logado com `22222222222`, **Quando** clico em **Extratos** na sidebar, **Então** sou levado a `extrato.html` e a tela usa o CPF `22222222222` da sessão (sem reinformar); o item **Extratos** passa a ficar destacado como ativo na sidebar.

---

### História de Usuário 4 — Sair da sessão (Prioridade: P1)

Como investidor (ou usuário de homologação), quero sair da sessão atual para alternar entre perfis.

**Por que esta prioridade**: Habilita o teste de múltiplos perfis em homologação; é o único mecanismo de troca de CPF.

**Teste Independente**: Clicar em **Sair** no cabeçalho da Home e verificar redirecionamento para `login.html`.

**Cenários de Aceitação**:

1. **Dado** que estou na Home logado com qualquer CPF, **Quando** clico em **Sair**, **Então** sou levado para `login.html` e a sessão é limpa (acessar `index.html` diretamente redireciona de volta ao login — ver F2).

---

### Casos Extremos

- **Acesso a `index.html` sem sessão**: redireciona para `login.html` (guard fornecido por F2 via `requireAuth()`).
- **Backend offline**: a UI deve exibir "Erro ao consultar. Verifique se o backend está em execução."
- **Lista de proventos vazia**: o card deve exibir "Nenhum provento no período" em vez de quebrar.

## Requisitos *(obrigatório)*

### Requisitos Funcionais

- **RF-001**: O sistema DEVE expor `GET /api/home/{cpf}` retornando o payload definido em `docs/architecture/plan.md` (seção "Contratos da API").
- **RF-002**: O sistema DEVE retornar `404` com `{ "erro": "CPF não encontrado", "cpf": "<cpf>" }` para CPFs ausentes da base mockada.
- **RF-003**: A Home DEVE exibir, ao carregar, sidebar de navegação (com **Início** ativo e link **Extratos**), botão **Sair** no canto superior direito, banner duplo (crescimento patrimonial dos **últimos 30 dias** + proventos dos **últimos 90 dias**) com card de patrimônio total ao lado, card **Minha Carteira** (donut + tabela classe/valor/percentual) e gráfico de **Evolução Patrimonial** com painel lateral listando os meses — utilizando o CPF lido de `auth.getCpf()` (sessão do login mock). Não há card **Proventos** separado: o total de proventos aparece exclusivamente como segunda frase do banner duplo.
- **RF-004**: Valores monetários DEVEM ser formatados em padrão brasileiro (`R$ 187.450,32`).
- **RF-005**: Percentuais DEVEM ser exibidos com 2 casas decimais e símbolo `%`.
- **RF-006**: A UI DEVE exibir estado de **loading** enquanto aguarda a resposta do backend.
- **RF-007**: O painel lateral do gráfico de evolução DEVE listar os meses disponíveis em `evolucaoPatrimonial` em ordem decrescente, usando o `rotuloLista` já formatado pelo backend (ex.: `Maio/26`, `Abril/26`) e o `valor` de cada mês. O eixo X do gráfico de linha DEVE usar o `rotuloGrafico` (ex.: `MAI. 26`, `ABR. 26`) na ordem cronológica crescente em que vem do backend.
- **RF-008**: A UI DEVE exibir mensagem amigável quando o backend retornar `404`.
- **RF-009**: A Home DEVE chamar `auth.requireAuth()` no início do bootstrap; se não houver CPF na sessão, redireciona para `login.html` (responsabilidade compartilhada com F2).
- **RF-010**: O cabeçalho DEVE conter botão **Sair** que executa `auth.clearCpf()` e redireciona para `login.html`.
- **RF-011**: A navegação para o Extrato DEVE ocorrer pelo item **Extratos** na sidebar (sem reinformar CPF; a tela de Extrato lê o CPF da mesma sessão). Não há botão "Ver Extrato" inline.
- **RF-012**: A UI **não** deve realizar nenhuma agregação, soma, média ou variação sobre os dados recebidos. Todos os totais e rótulos visíveis nascem prontos no `home.json` (princípio do snapshot pré-agregado descrito em [`plan.md` §4.2](../../architecture/plan.md)). Exceção: formatação de moeda BRL.

### Entidades-Chave

- **InvestorHome**: visão consolidada (`cpf`, `nome`, `referencia`, `resumo`, `carteira`, `evolucaoPatrimonial`).
- **ResumoPatrimonial**: `patrimonioTotal`, `crescimento30DiasValor`, `crescimento30DiasPercentual`, `proventos90Dias`.
- **CarteiraClasse**: `classe` (Renda Fixa | Renda Variável), `valor`, `percentual` (lista; soma dos `percentual` = 100,00).
- **EvolucaoPatrimonialItem**: `periodo` (`YYYY-MM`), `rotuloGrafico` (compacto MAIÚSCULO ex.: `MAI. 26` — eixo X), `rotuloLista` (extenso ex.: `Maio/26` — painel lateral), `valor` (12 itens em ordem cronológica crescente).
- **InvestorRepository** (porta): nesta feature expõe **apenas** `get_home(cpf)`. O método `get_extrato` será acrescentado em [F4](../f4-consulta-extrato/spec.md).

> Proventos aparecem na Home **apenas como total agregado** em `resumo.proventos90Dias`. A lista detalhada de proventos é vista no Extrato (movimentações com `tipo` de provento).

## Critérios de Aceite *(obrigatório)*

A feature é considerada **concluída** quando todos os itens abaixo são verdadeiros. O agent `sdd-implementer` executa contra esta lista; o `sdd-reviewer` valida.

### Funcional (comportamento observável)

| ID | Cenário | Input | Output Esperado |
|----|---------|-------|-----------------|
| CA-F-001 | CPF válido (cenário feliz) | `GET /api/home/11111111111` | `200` com payload completo de `InvestorHome` para Investidor A |
| CA-F-002 | CPF válido alternativo | `GET /api/home/33333333333` | `200` com payload de Investidor C (perfil renda variável) |
| CA-F-003 | CPF inexistente | `GET /api/home/99999999999` | `404` com `{ "erro": "CPF não encontrado", "cpf": "99999999999" }` |
| CA-F-004 | Acesso a `index.html` sem sessão | Abrir URL em aba nova sem login | Redireciona para `login.html` (via `requireAuth`) |
| CA-F-005 | Backend offline | UI tenta consultar com backend desligado | UI exibe mensagem de erro de conexão; não quebra |
| CA-F-006 | Valor monetário no card de patrimônio | Backend retorna `187450.32` | UI exibe `R$ 187.450,32` |
| CA-F-007 | Percentual no banner | Backend retorna `crescimento30DiasPercentual: 4.76` | UI exibe `4,76%` |
| CA-F-008 | Navegação para Extrato | Click em **Extratos** na sidebar após login com `22222222222` | Abre `extrato.html`; tela usa CPF `22222222222` da sessão; item **Extratos** vira o ativo |
| CA-F-009 | Botão Sair | Click em **Sair** na Home | Sessão limpa; redireciona para `login.html` |

### Não-funcional / qualidade observável

- [ ] Tempo de carregamento da Home (após redirect do login) inferior a **1 segundo** em ambiente local.
- [ ] 100% dos campos definidos em `InvestorHome` são exibidos para os 3 CPFs mockados.
- [ ] Trocar entre os 3 CPFs mockados (Sair + login) resulta em Home visualmente diferente em pelo menos 4 blocos (banner, patrimônio, carteira, evolução).
- [ ] `GET /api/home/{cpf}` documentado automaticamente em `http://localhost:8000/docs` (Swagger gerado pelo FastAPI).
- [ ] `uvicorn app.main:app` sobe sem erro; Home carrega em `:8080` sem erro de console.

### Processo, escopo e arquitetura

- [ ] Todas as tasks de [`tasks.md`](tasks.md) marcadas `[x]`.
- [ ] **RF-001 a RF-012** implementados.
- [ ] Contrato de `GET /api/home/{cpf}` bate exatamente com [plan.md §4.2](../../architecture/plan.md) (nomes, tipos, `rotuloGrafico`/`rotuloLista`).
- [ ] Backend hexagonal: rota chama a porta `InvestorRepository`; domínio não importa adapter ([ADR 0002](../../architecture/decisions/0002-persistencia-dados.md)).
- [ ] Princípio do snapshot pré-agregado respeitado: nenhuma agregação no front (RF-012); única formação permitida é BRL via `Intl.NumberFormat`.
- [ ] Layout entregue é **visualmente aderente** aos prints da seção *Referência Visual* (proporções, hierarquia, posicionamento dos blocos).
- [ ] CSS da feature **não redeclara** cores, fontes ou espaçamentos: tudo vem de [`UX/tokens.md`](../../architecture/UX/tokens.md) via `var(--token)`. Classes utilizadas pertencem ao catálogo de [`UX/components.md`](../../architecture/UX/components.md). Cores no Chart.js vêm de `getComputedStyle`, não de hex hardcoded.
- [ ] Itens de **Não-Escopo** NÃO foram implementados.
- [ ] Sem `TODO`/`FIXME` ou código morto.
