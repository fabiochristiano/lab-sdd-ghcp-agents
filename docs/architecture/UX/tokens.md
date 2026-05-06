# Design Tokens — Jornada do Investidor

Tokens canônicos extraídos dos prints em `docs/architecture/UX/*.png`.
**Texto vence imagem.** Quando um print parecer divergente do token, o token é a verdade — registre o ajuste necessário no print, não no código.

---

## 1. Cores

### 1.1 Marca / Primárias

| Token              | Hex       | Uso                                                                  |
|--------------------|-----------|----------------------------------------------------------------------|
| `--color-primary`  | `#0A1E6B` | Sidebar, banner do gráfico, donut Renda Fixa, títulos `<h2>`         |
| `--color-primary-2`| `#5B6CF0` | Donut Renda Variável, gradiente do gráfico de evolução               |
| `--color-accent`   | `#F5C542` | Botão "ENTRAR" (CTA principal)                                       |
| `--color-cyan`     | `#33B8D4` | Labels (CPF, "Início", "Extratos", "SAIR"), links de navegação       |

### 1.2 Semânticas

| Token            | Hex       | Uso                                |
|------------------|-----------|------------------------------------|
| `--color-success`| `#0D8C5C` | Badge "ENTRADA" no extrato         |
| `--color-danger` | `#C62828` | Badge "SAÍDA" no extrato           |

### 1.3 Neutros

| Token            | Hex       | Uso                                |
|------------------|-----------|------------------------------------|
| `--color-bg`     | `#F5F5F7` | Fundo da aplicação                 |
| `--color-surface`| `#FFFFFF` | Cards e tabelas                    |
| `--color-text`   | `#2A2A3A` | Texto de corpo                     |
| `--color-muted`  | `#8A8A99` | Texto secundário, cabeçalho de tabela, valores percentuais |
| `--color-border` | `#E5E5EC` | Bordas de tabela e separadores     |
| `--color-field`  | `#F0F0F3` | Fundo do campo de input            |

---

## 2. Tipografia

| Token         | Valor                                                | Uso                          |
|---------------|------------------------------------------------------|------------------------------|
| `--font-sans` | `-apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` | Toda a UI       |
| `--fs-h1`     | `2rem` (~32px)                                       | Título de tela ("Extratos")  |
| `--fs-h2`     | `1.25rem` (~20px)                                    | Título de card / data        |
| `--fs-body`   | `0.95rem` (~15px)                                    | Texto padrão                 |
| `--fs-small`  | `0.8rem` (~13px)                                     | Labels, cabeçalho de tabela  |
| `--fw-regular`| `400`                                                | Corpo                        |
| `--fw-bold`   | `600`                                                | Títulos, valores destacados  |
| `--fw-cta`    | `700`                                                | Botão "ENTRAR"               |

---

## 3. Espaçamento (escala 4px)

| Token   | Valor | Uso típico                          |
|---------|-------|-------------------------------------|
| `--sp-1`| `4px` | Gap fino (label/input)              |
| `--sp-2`| `8px` | Padding interno de células          |
| `--sp-3`| `16px`| Padding padrão de card              |
| `--sp-4`| `24px`| Margem entre cards                  |
| `--sp-5`| `32px`| Padding horizontal de botão         |
| `--sp-6`| `48px`| Margens grandes / topo de seção     |

---

## 4. Forma e elevação

| Token            | Valor                            | Uso                          |
|------------------|----------------------------------|------------------------------|
| `--radius`       | `8px`                            | Cards, inputs                |
| `--radius-lg`    | `24px`                           | Botão "ENTRAR" (pílula)      |
| `--radius-pill`  | `9999px`                         | Badges "ENTRADA"/"SAÍDA"     |
| `--shadow-card`  | `0 1px 3px rgba(0, 0, 0, 0.06)`  | Cards padrão                 |

---

## 5. Layout

| Token              | Valor   | Uso                                   |
|--------------------|---------|---------------------------------------|
| `--sidebar-width`  | `72px`  | Largura fixa da sidebar de navegação  |
| `--container-max`  | `1200px`| Largura máxima do conteúdo            |

---

## Notas de uso para os agentes

- **Não declare cores ou fontes fora deste arquivo.** Sempre referencie via `var(--token)`.
- **Cores usadas em JS (Chart.js):** ler via
  `getComputedStyle(document.documentElement).getPropertyValue('--color-primary').trim()`.
- **Mudou um token?** Atualize aqui e regere `styles.css`. Nenhuma tela precisa mudar.
