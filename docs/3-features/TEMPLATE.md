
# Especificação de Funcionalidade: [NOME_DA_FUNCIONALIDADE]

**Criado em**: [DATA]  
**Status**: Rascunho  

## Resumo Executivo

<!--
  Condensação da spec em 3-5 pontos principais.
  Serve como referência rápida para o agente e desenvolvedores.
  Atualize sempre que a spec mudar significativamente.
-->

- **Objetivo**: [Uma frase descrevendo o que a funcionalidade faz]
- **Usuário principal**: [Quem usa]
- **Valor entregue**: [Por que isso importa]
- **Escopo**: [O que está incluído / excluído]
- **Critério de sucesso principal**: [Métrica mais importante]

## Não-Escopo *(obrigatório)*

<!--
  Declare explicitamente o que NÃO faz parte desta funcionalidade.
  Protege o escopo contra expansão implícita e alinha expectativas.
  Mínimo 1 item.
-->

- [O que está fora do escopo e motivo da exclusão]

## Suposições

- [Suposição e base para assumi-la]

## Cenários de Usuário & Testes *(obrigatório)*

### História de Usuário 1 - [Título Breve] (Prioridade: P1)

[Descreva esta jornada de usuário em linguagem simples]

**Por que esta prioridade**: [Explique o valor]

**Teste Independente**: [Como pode ser testado isoladamente]

**Cenários de Aceitação**:

1. **Dado** [estado inicial], **Quando** [ação], **Então** [resultado esperado]
2. **Dado** [estado inicial], **Quando** [ação], **Então** [resultado esperado]

---

### História de Usuário 2 - [Título Breve] (Prioridade: P2)

[Descreva]

**Por que esta prioridade**: [Explique]

**Teste Independente**: [Descreva]

**Cenários de Aceitação**:

1. **Dado** [estado inicial], **Quando** [ação], **Então** [resultado esperado]

---

### Casos Extremos

- O que acontece quando [condição de contorno]?
- Como o sistema lida com [cenário de erro]?

## Requisitos *(obrigatório)*

### Requisitos Funcionais

- **RF-001**: O sistema DEVE [capacidade específica]
- **RF-002**: O sistema DEVE [capacidade específica]
- **RF-003**: Os usuários DEVEM ser capazes de [interação-chave]

### Entidades-Chave *(incluir se a funcionalidade envolve dados)*

- **[Entidade 1]**: [O que representa, atributos-chave sem implementação]

## Critérios de Aceite *(obrigatório)*

<!--
  Esta seção substitui as antigas "Critérios de Sucesso", "Critérios de Conformidade" e "Definition of Done".
  Tudo o que o time/agente precisa para considerar a feature **concluída** vive aqui, em 3 subseções:
    - Funcional: cenários testáveis (caso feliz, erro, borda).
    - Não-funcional: qualidade observável (performância, documentação, ergonomia).
    - Processo, escopo e arquitetura: tasks fechadas, ADRs respeitados, não-escopo não vazado, sem `TODO`.
-->

A feature é considerada **concluída** quando todos os itens abaixo são verdadeiros. O agent `sdd-implementer` executa contra esta lista; o `sdd-reviewer` valida.

### Funcional (comportamento observável)

| ID | Cenário | Input | Output Esperado |
|----|---------|-------|-----------------|
| CA-F-001 | [Cenário feliz principal] | [Dados de entrada válidos] | [Resultado esperado] |
| CA-F-002 | [Cenário de erro] | [Dados inválidos ou incompletos] | [Mensagem de erro ou comportamento] |
| CA-F-003 | [Caso de borda] | [Limite ou condição extrema] | [Comportamento esperado] |

### Não-funcional / qualidade observável

- [ ] [Métrica mensurável — ex.: tempo de carga < 1s em ambiente local]
- [ ] [Documentação automática do contrato — ex.: endpoint listado no Swagger]
- [ ] [Ergonomia / experiência — ex.: nenhuma chamada de API em tela X]

### Processo, escopo e arquitetura

- [ ] Todas as tasks de [`tasks.md`](tasks.md) marcadas `[x]`.
- [ ] **RF-001 a RF-NNN** implementados.
- [ ] Contratos batem com [plan.md](../../architecture/plan.md) (seções relevantes).
- [ ] ADRs aplicáveis respeitados.
- [ ] Itens de **Não-Escopo** NÃO foram implementados.
- [ ] Sem `TODO`/`FIXME` ou código morto.
