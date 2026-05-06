# Componentes — Jornada do Investidor

Catálogo dos componentes implementados em [`styles.css`](./styles.css).
Use as classes listadas; **não invente novas** sem registrar aqui antes.

---

## Layout

### `.app`
Wrapper raiz com `display: flex`. Contém `.sidebar` + `.main`.

### `.sidebar`
Barra lateral vertical (largura `--sidebar-width`, fundo `--color-primary`).
Conteúdo: links de navegação verticais centralizados.

```html
<aside class="sidebar">
  <a href="index.html" class="sidebar__link sidebar__link--active">Início</a>
  <a href="extrato.html" class="sidebar__link">Extratos</a>
</aside>
```

### `.main`
Área de conteúdo à direita da sidebar. Padding `--sp-4`.

### `.topbar`
Linha superior com link "SAIR" alinhado à direita.

### `.container`
Wrapper com `max-width: --container-max` para centralizar conteúdo.

---

## Tela / Cabeçalho

### `<h1>` / `<h2>`
- `<h1>` — título da tela (ex.: "Extratos"). Cor `--color-text`, peso 400.
- `<h2>` — título de card ou data de seção (ex.: "Minha Carteira", "4 DE MAIO DE 2026"). Cor `--color-primary`, peso 600.

---

## Cards

### `.card`
Container branco com sombra. Use para Minha Carteira, blocos da Home, etc.

```html
<section class="card">
  <h2>Minha Carteira</h2>
  …
</section>
```

### `.card--banner-primary`
Variante de card com fundo `--color-primary` e texto branco.
Use para o **banner do gráfico Evolução Patrimonial**.

```html
<section class="card card--banner-primary">
  <h2>Evolução Patrimonial</h2>
  <canvas id="grafico-evolucao"></canvas>
</section>
```

### `.card--total`
Variante para o destaque "Seu patrimônio cresceu …" com valor à direita.
Layout horizontal; valor com `--fs-h2`.

---

## Formulário (login)

### `.field`
Agrupa label + input com fundo `--color-field`.

```html
<div class="field">
  <label for="cpf">CPF</label>
  <input id="cpf" name="cpf" autocomplete="off" />
</div>
```

### `.btn`
Botão principal. Fundo `--color-accent`, texto `--color-primary`, formato pílula.

```html
<button type="submit" class="btn">ENTRAR</button>
```

---

## Tabela (extrato)

### `.table`
Tabela base do extrato. Cabeçalho usa `--color-muted` + `--fs-small`.
Bordas em `--color-border`.

```html
<table class="table">
  <thead>
    <tr><th></th><th>Movimentação</th><th>Produto</th>…</tr>
  </thead>
  <tbody>…</tbody>
</table>
```

### `.badge`
Pílula para tipo de movimentação. Largura mínima fixa (`5rem`) e texto centralizado para alinhar colunas em listas. Modificadores:
- `.badge--entrada` — fundo `--color-success`, texto branco.
- `.badge--saida` — fundo `--color-danger`, texto branco.

```html
<span class="badge badge--entrada">ENTRADA</span>
```

---

## Utilitários

| Classe       | Uso                                       |
|--------------|-------------------------------------------|
| `.muted`     | Texto secundário (`--color-muted`).       |
| `.text-right`| Alinhamento à direita.                    |
| `.text-cyan` | Cor `--color-cyan` (para "SAIR" etc.).    |

---

## Regra de ouro

> **HTML monta. CSS decide aparência.**
>
> Se você (agente ou humano) precisa de uma cor, fonte ou espaçamento que não está em [`tokens.md`](./tokens.md) ou de um componente fora deste catálogo, **pare** e registre antes de codar. Telas (F2, F3, F4) são *composição* de componentes, não redefinição de estilos.
