# Coding Guidelines

Regras de código deste repositório. Aplicáveis a todo arquivo gerado.

## Princípios

- **Simplicidade > conveniência.** Soluções explícitas, mesmo com mais código, se reduzirem acoplamento.
- **Clareza > abstração.** Abstração só quando esconder complexidade real. Se exige navegar 3 arquivos para entender, é prematura.
- **Sustentável > esperto.** Código que um colega médio do time consegue ler, depurar e modificar sem medo.

> Referência: [Write code you can understand at 2am](https://www.pcloadletter.dev/blog/clever-code/)

## Regras obrigatórias

- **ADR para decisão não trivial** (arquitetura, framework, contrato de API, estratégia de performance).
- **Sem `TODO` no código.** Dívida vai para tasks.
- **Sem dependência silenciosa.** Toda nova lib precisa estar em ADR ou task explícita.
- **Sem código especulativo.** Sem flags "para o futuro", sem abstrações sem cliente real.

## Estilo

- **Funções lineares** são aceitáveis se a intenção for clara. Não fragmente para diminuir LOC.
- **Extraia função** quando: esconder complexidade, criar abstração reutilizável, nomear conceito importante.
- **Comentários** só para intenção, suposição não óbvia, restrição de performance/segurança. Nunca para parafrasear código.

## Concorrência

- **Padrão: síncrono.** `async` só com I/O externo, coordenação ou requisito explícito.
- Computação pura é sempre síncrona.

## Testes

- TDD **estratégico**, não dogmático. Pense no design primeiro.
- Testes validam **comportamento**, não implementação.
- Hierarquia de doubles: **real > fake > stub > mock**. Se um teste com mock quebra em refatoração sem mudança de comportamento, ele testa implementação — substitua.

## Erros

- Tratamento explícito para falhas esperadas. Exceções só para casos realmente excepcionais.
- Nunca engula erro com `try/except` vazio.

## Performance

- Estime antes de otimizar (raciocínio de guardanapo).
- Se o ganho não muda comportamento perceptível do sistema, **não otimize**.

## Refatoração

Refatore quando há motivo concreto: alto custo de mudança, bug recorrente, gargalo medido, dívida bloqueando evolução. Não refatore por "limpeza".

## Git

Commits seguem [Conventional Commits](https://www.conventionalcommits.org/) e [Chris Beams](http://chris.beams.io/posts/git-commit/).

## Pull Requests

Todo PR responde: **o que mudou?** **por que?** **breaking change?**

PR é "grande" (e deve ser quebrado) se: > 300–500 linhas, > 5–10 arquivos, ou mistura arquitetura + lógica + UI. Regra prática: revisor entende e testa em 30–60 min.
