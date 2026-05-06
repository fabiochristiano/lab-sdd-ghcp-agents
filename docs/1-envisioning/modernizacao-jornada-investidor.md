# Envisioning: Modernização da Jornada do Investidor

> **Status:** Aprovado
> **Última atualização:** 2026-05-04
> **Versão:** 1.0

---

## 1. Contexto do Cliente

### 1.1 Cliente Direto

| Aspecto | Informação |
|---------|------------|
| **Empresa/Time** | Time de Modernização da Jornada do Investidor |
| **Domínio** | Mercado financeiro — pessoa física |
| **Escala do time** | Pequeno (squad dedicado, <10 devs) |
| **Canais** | CLI legada (estado atual) e Web (alvo) |

### 1.2 Cliente Final

| Aspecto | Informação |
|---------|------------|
| **Perfil** | Investidor pessoa física que consulta sua posição consolidada e movimentações |
| **Volume esperado** | Alto (centenas de milhares de consultas mensais quando integrado aos sistemas internos) |
| **Volume atual desta release** | Baixo — primeira versão consome um conjunto curado de dados de homologação (3 perfis representativos) antes da integração com os sistemas internos |
| **Contexto de uso** | Consulta on-demand a partir de CPF |

### 1.3 Contexto Adicional

Existe uma aplicação interna em Python que recebe um CPF via linha de comando e retorna, em formato textual, dados consolidados do investidor (patrimônio, proventos, carteira, evolução, extrato). Essa ferramenta é hoje utilizada por times internos de operação e suporte. A modernização visa transformar essa experiência em um portal Web (Frontend + Backend + API REST), preservando a regra de negócio e expondo contratos explícitos para reuso em outros canais.

> **Observação sobre dados:** os payloads exibidos nas specs e o conteúdo dos arquivos `data/<cpf>/home.json` e `data/<cpf>/extrato.json` representam um **snapshot curado de dados de homologação**, fornecido pelo time de produto, válido apenas para esta primeira release. O acesso a esses dados é isolado por uma porta no estilo hexagonal (ver [ADR 0002](../architecture/decisions/0002-persistencia-dados.md)), de modo que a integração com os sistemas internos definitivos — tratada em release subsequente — substitua o adapter sem alterar domínio nem endpoints.

---

## 2. Foco do Projeto

### Problema Priorizado

A regra de consulta de jornada do investidor está acoplada a uma ferramenta CLI procedural, sem contrato explícito, sem reuso e sem experiência visual. Modernizar significa expor essa regra como **API REST** e oferecer **experiência Web** para o investidor.

| Aspecto | Decisão |
|---------|---------|
| **Foco escolhido** | Reconstruir a experiência do investidor como Web (Home + Extrato), com API REST e contratos versionados |
| **Justificativa** | Habilita reuso da regra em outros canais (mobile, parceiros), reduz dependência da CLI legada e melhora a experiência do investidor |
| **Escopo desta release** | Tela Home (resumo consolidado), Tela Extrato (lista completa de movimentações do snapshot, sem filtro por período), API REST com 2 endpoints, base de homologação com 3 perfis |
| **Fora do escopo desta release** | Autenticação real (login desta release é mock 100% frontend — ver [ADR 0004](../architecture/decisions/0004-login-mockado.md)), persistência transacional em banco, integração com sistemas internos definitivos, paginação, exportação, multiusuário simultâneo, deploy em produção |

---

## 3. Usuários Alvo

### 3.1 Investidor pessoa física (cliente final)

Pessoa física que deseja consultar sua posição consolidada e movimentações.

**Necessidades principais:**
- Visualizar patrimônio total e crescimento recente
- Entender composição da carteira (renda fixa vs. variável)
- Acompanhar proventos recebidos
- Consultar movimentações detalhadas (lista completa do snapshot)

### 3.2 Áreas internas de operação e suporte

Times internos que hoje usam a CLI legada para inspecionar dados de investidor.

**Necessidades principais:**
- Acesso à mesma informação em formato visual
- Continuidade temporária com a CLI durante a transição

---

## 4. Diagnóstico: Dores Conhecidas

### 4.1 Dores de Negócio

| Problema | Impacto | Fonte |
|----------|---------|-------|
| Experiência limitada a terminal | Inviável para o investidor final; baixa adoção entre canais digitais | Operação atual |
| Sem contrato explícito de dados | Cada novo canal (mobile, parceiro) reimplementa a regra do zero | Operação atual |
| Lógica acoplada a I/O textual | Mudança de UI ou de canal exige tocar a regra de negócio | Operação atual |

**Área de impacto principal:**
- Experiência do usuário final
- Crescimento/escalabilidade

### 4.2 Dores Técnicas

| Categoria | Problema | Impacto |
|-----------|----------|---------|
| Manutenibilidade | Domínio, entrada e saída no mesmo arquivo procedural | Difícil testar, evoluir e reutilizar |
| Integração | Sem API; consumo só via terminal | Impossível compor com outros canais |
| Agilidade | Sem separação de camadas | Qualquer mudança na UI afeta a regra |

---

## 5. Jornada do Usuário

```mermaid
flowchart LR
    subgraph Hoje[Hoje - CLI]
        A1[Executa script Python] --> A2[Informa CPF via parametro] --> A3[Le saida textual no terminal]
    end
    subgraph Futuro[Futuro - Web]
        U1[Acessa portal Web] --> U2[Login mock - CPF e senha] --> U3[Visualiza resumo consolidado na Home]
        U3 --> U4[Navega para Extrato pela sidebar] --> U6[Visualiza movimentacoes agrupadas por data]
        U3 --> U7[Sair - troca de perfil]
    end
    Hoje --> Futuro
```

### 5.1 Fase: Login mock

| Momento | Canal |
|---------|-------|
| Acessa portal Web | Web |
| Informa CPF e senha (qualquer) | Web |
| Sessão iniciada com CPF persistido em `sessionStorage` | Web |

### 5.2 Fase: Consulta Home

| Momento | Canal |
|---------|-------|
| Visualiza patrimônio total e crescimento | Web |
| Visualiza composição da carteira | Web |
| Visualiza proventos recebidos | Web |
| Visualiza evolução patrimonial | Web |
| Navega para Extrato | Web |
| Sai da sessão (troca de perfil) | Web |

### 5.3 Fase: Consulta Extrato

| Momento | Canal |
|---------|-------|
| Visualiza lista completa de movimentações agrupadas por data | Web |
| Volta para Home pela sidebar | Web |
| Sai da sessão | Web |

---

## 6. Objetivos Estratégicos

### Objetivo de Negócio

Disponibilizar, em canal Web, a mesma informação consolidada hoje obtida via CLI, com qualidade visual adequada ao cliente final e contratos reaproveitáveis pelos demais canais.

### Objetivo Técnico

Entregar uma versão web composta por:
- Backend Python (FastAPI) com 2 endpoints REST
- Frontend Web composto por página de login (mock 100% frontend), Home e Extrato
- Camada de dados isolada, baseada em snapshot curado de homologação
- Estrutura de specs e ADRs versionada que documenta as decisões de arquitetura

### KPIs de Sucesso

| KPI | Meta | Baseline Atual |
|-----|------|----------------|
| Disponibilidade da API em homologação | ≥ 99% | N/A (não existe API) |
| Tempo de resposta P95 dos endpoints | < 500 ms | N/A |
| Tempo médio para consultar Home no portal | < 5 s ponta a ponta | N/A |
| Aderência da implementação aos contratos da API Spec | 100% dos critérios de conformidade | N/A |

---

## 7. Restrições e Considerações

### Restrições Críticas

- **Reaproveitamento da linguagem do legado:** o time já mantém Python; mudar de stack aumentaria custo de manutenção sem ganho proporcional.
- **Nenhuma dependência de cloud nesta release:** ambiente de homologação local ou em VM interna.
- **CPFs sintéticos no snapshot de homologação:** não validar dígito verificador nesta release; a integração com sistemas internos definitivos trará dados reais e validações adicionais.

### Dependências de Sistemas

- Python 3.11+ no ambiente de execução
- Navegador moderno (Chrome/Edge) para consumo do frontend
- Integração futura (fora do escopo desta release) com sistemas internos definitivos que substituirá o snapshot de homologação

### Princípios Não-Negociáveis

- **Specs antes de código:** toda implementação parte de uma spec versionada
- **Contratos explícitos:** API Spec define request/response antes da implementação
- **Separação de camadas:** domínio, dados e apresentação isolados desde a primeira release

---

## 8. Equipe do Projeto

**Cliente:** Time de Modernização da Jornada do Investidor

**Equipe técnica:** Squad de modernização

---

## Referências

- [Kickoff — quebra em épico/features](../2-kickoff/modernizacao-jornada-investidor.md)
- [Plano de arquitetura](../architecture/plan.md)
- [ADR 0001 — Stack do Backend](../architecture/decisions/0001-stack-backend.md)
- [ADR 0002 — Persistência de Dados](../architecture/decisions/0002-persistencia-dados.md)
- [ADR 0003 — Stack do Frontend](../architecture/decisions/0003-stack-frontend.md)
- [ADR 0004 — Login Mockado](../architecture/decisions/0004-login-mockado.md)

---


