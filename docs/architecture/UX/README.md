# UX — Fonte de Verdade Visual

Esta pasta é o **handoff de design** para a Jornada do Investidor.
Tudo aqui é canônico e versionado. As specs F2/F3/F4 referenciam estes arquivos.

## Hierarquia (do mais determinístico ao menos)

| Camada       | Arquivo(s)                                    | Decide                              |
|--------------|-----------------------------------------------|-------------------------------------|
| **Tokens**   | [`tokens.md`](./tokens.md)                    | Cores, tipografia, spacing, raio    |
| **Componentes** | [`components.md`](./components.md)         | Quais classes existem e quando usar |
| **Implementação** | [`styles.css`](./styles.css)             | CSS pronto para o frontend          |
| **Telas (composição)** | `*.png`                              | Que componentes em qual ordem       |

## Regras de precedência

1. **Token vence print.** Se um pixel do PNG sugerir cor diferente do token, o token é a verdade. Ajuste o print, não o código.
2. **Componente vence improvisação.** Se a tela precisa de algo, primeiro veja [`components.md`](./components.md). Componente não existe? Registre lá antes de codar.
3. **Print decide composição.** Que componentes aparecem na tela, em qual ordem, com quais dados — isso vem do PNG.

## PNGs disponíveis

| Arquivo                                  | Tela                                      |
|------------------------------------------|-------------------------------------------|
| `login.png`                              | F2 — Login (CPF + botão ENTRAR)           |
| `menu.png`                               | F2/F3/F4 — Sidebar de navegação           |
| `home-total.png`                         | F3 — Visão completa da Home               |
| `home-cabecalho-minha-carteira.png`      | F3 — Banner "Seu patrimônio…" + donut     |
| `home-evolucao-patrimonial.png`          | F3 — Card escuro com gráfico de linha     |
| `extrato.png`                            | F4 — Lista de movimentações por data      |

## Fluxo no lab

1. **F1** copia [`styles.css`](./styles.css) para `frontend/assets/styles.css`.
2. **F2/F3/F4** consomem as classes definidas em [`components.md`](./components.md).
3. Se a paleta mudar, atualiza-se [`tokens.md`](./tokens.md) → regera-se [`styles.css`](./styles.css) → todas as telas refletem.

## Para o `sdd-implementer`

- Antes de gerar HTML/CSS, **leia [`tokens.md`](./tokens.md) e [`components.md`](./components.md)**.
- **Não declare** cores, fontes ou espaçamentos no CSS da feature.
- Para cores em JS (Chart.js), leia via `getComputedStyle(document.documentElement).getPropertyValue('--color-...')`.

## Para o `sdd-reviewer`

Rejeite (severidade ALTO) se:
- A tela declarar `color: #...` ou `font-family: ...` fora dos tokens.
- A tela criar nova classe sem registro em [`components.md`](./components.md).
- O HTML não usar as classes do catálogo onde elas se aplicariam.
