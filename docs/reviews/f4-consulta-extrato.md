# Revisão — feature `f4-consulta-extrato`

> Data: 2026-05-06 · Revisor: sdd-reviewer

🎯 Alvo
- `backend/app/domain/models/extrato.py`
- `backend/app/domain/ports/investor_repository.py`
- `backend/app/adapters/outbound/json_investor_repository.py`
- `backend/app/main.py` (rota `/api/extrato/{cpf}`)
- `frontend/extrato.html`
- `frontend/assets/app.js` (bootstrap/render Extrato)
- `frontend/assets/styles.css` + `docs/architecture/UX/styles.css` + `UX/components.md` (`.badge`)

📚 Fontes
- Spec: `docs/3-features/f4-consulta-extrato/spec.md`
- Tasks: `docs/3-features/f4-consulta-extrato/tasks.md`
- Plan: `docs/architecture/plan.md` §4.3, §7.1, §7.2
- ADRs: 0001, 0002, 0003, 0004

✅ Conformidade
- Modelos `MovimentacaoExtrato` / `ExtratoResponse` aderentes a plan §4.3 (campos exatos, `dataExtenso`, `natureza` enum).
- Porta crescida incrementalmente: `get_home` (F3) + `get_extrato` (F4); domínio sem I/O.
- Adapter implementa leitura JSON e ordenação `data` desc no backend (RF-005 / CA-F-001).
- Rota `GET /api/extrato/{cpf}` reutilizando a mesma instância `repo`, sem `Depends()` (plan §7.1) e 404 padronizado (CA-F-003).
- Frontend gated por `data-page="extrato"`, usa `requireAuth()`/`getCpf()`/`clearCpf()` (RF-008/009/010, CA-F-006/008/009/010).
- Agrupamento por `dataExtenso` como chave literal, sem formatação de data no front (RF-011 / CA-F-004).
- Lista vazia tratada (CA-F-007); 404 e erro de rede tratados.
- RF-004 atendido (sem inputs de data, sem botão Filtrar, sem "Voltar para Home" inline, sem nome do investidor).
- Alteração em `.badge` (min-width + center) feita no token canônico `UX/styles.css` e re-copiada para `frontend/assets/styles.css`, com atualização em `UX/components.md` — caminho previsto pela spec.

⚠️ Divergências

1. [MÉDIO][DIVERGÊNCIA] Badge renderizado na **primeira** coluna em `frontend/assets/app.js` (`renderExtrato`).
   - esperado: texto literal de RF-006 lista `Movimentação, Produto, Instituição, Quantidade, Preço Unitário, Valor Total e badge da natureza` — badge ao final.
   - encontrado: badge é a 1ª `<td>`/`<th>` da linha.
   - fonte: spec.md §RF-006 vs. `UX/components.md` (exemplo `.table` mostra badge à esquerda) e `UX/extrato.png` (não inspecionado).
   - ação: confirmar contra `UX/extrato.png`. Se o print mostra badge à esquerda → atualizar texto de RF-006 para refletir a ordem real. Se à direita → reverter ordem das colunas em `renderExtrato` para `Movimentação, Produto, …, Valor Total, badge`.

2. [BAIXO][FALTA] Tarefas de "Fase: Validação contra a Spec" e "Fase: Critérios de Aceite" em `tasks.md` permanecem `[ ]`, bem como o item `[P] Validar manualmente via Swagger`.
   - ação: após validação humana descrita em `lab-guide/04-consulta-extrato.md`, marcar `[x]`. Sem ação para o implementer.

🔒 Q&S
- 404 não vaza stacktrace; payload de erro padronizado (plan §6).
- Path traversal mitigado por composição `_base_dir / cpf / "extrato.json"` + `is_file()`. **Recomendação preventiva (BAIXO, fora do escopo desta feature):** validar formato de CPF (11 dígitos numéricos) na rota — F3 tampouco valida; tratar como hardening transversal.
- CORS restrito a `http://localhost:8080`, métodos `GET` (plan §7.1) ✅.
- `innerHTML` recebe campos do snapshot local controlado; consistente com F3.

📋 Veredito: **Aprovado com ressalvas**

A única ressalva material é a divergência #1 (ordem do badge vs texto literal de RF-006). Resolução: confirmar contra `UX/extrato.png` e atualizar spec **ou** código.
