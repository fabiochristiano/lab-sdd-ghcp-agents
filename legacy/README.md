# Legacy App — Jornada do Investidor

Aplicação Python legada (CLI) que consulta dados de investidor a partir de um snapshot JSON em `data/<cpf>/`.

> Versão 1.4.2 — código procedural, sem testes, sem locale, com prints diretos.
> Atualmente em produção; será substituída pela nova jornada Web (ver [`docs/`](../docs/)).

## Pré-requisitos

- Python 3.7+ (testado em 3.7 e 3.11)
- Snapshot disponível em `data/<cpf>/{home.json,extrato.json}`

CPFs disponíveis no snapshot:

| CPF           | Investidor       | Perfil                       |
|---------------|------------------|------------------------------|
| `11111111111` | Helena Soares    | RF 88% / RV 12%, R$ 250k     |
| `22222222222` | Lucas Pereira    | 50/50, R$ 180k               |
| `33333333333` | Camila Andrade   | RV 85%, R$ 320k              |

## Estrutura

```
legacy/
├── legacy_app.py         # entry point (argparse)
├── repositorio.py        # leitura dos JSONs em data/<cpf>/
├── relatorio_home.py     # imprime Home (resumo, carteira, evolução)
├── relatorio_extrato.py  # imprime Extrato (filtra período, totaliza)
└── utils.py              # normaliza_cpf, formata_brl/pct/data, parse_data
```

## Como rodar

A partir da pasta `legacy/`:

```powershell
cd legacy

# Home do investidor
python legacy_app.py --cpf 11111111111

# Extrato completo (todas as movimentações do snapshot)
python legacy_app.py --cpf 22222222222 --extrato
```

CPF aceita pontos e traço:

```powershell
python legacy_app.py --cpf 333.333.333-33
```

## Argumentos

| Argumento     | Obrigatório | Descrição                                              |
|---------------|-------------|--------------------------------------------------------|
| `--cpf`       | sim         | 11 dígitos (com ou sem pontuação).                     |
| `--extrato`   | não         | Se presente, exibe extrato em vez da Home.             |

O extrato sempre traz todas as movimentações do snapshot, ordenadas por data decrescente.

## Exit codes

| Código | Significado                                     |
|--------|-------------------------------------------------|
| `0`    | Sucesso.                                        |
| `1`    | CPF inválido (não tem 11 dígitos).              |
| `2`    | CPF não encontrado em `data/<cpf>/`.         |

## Limitações conhecidas

- Não tem testes automatizados.
- Saída fixa em terminal (sem opção JSON/CSV).
- Validação de CPF só checa formato (não valida dígitos).
- Tratamento de erros genérico em algumas situações (`FIXME` no código).
- Caminho de `data/` é relativo ao script — precisa rodar de dentro de `legacy/`.

Esses pontos são, justamente, o material que o lab vai modernizar.
