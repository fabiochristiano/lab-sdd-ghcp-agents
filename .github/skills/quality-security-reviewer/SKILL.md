---
name: quality-security-reviewer
description: Checklist de revisão de qualidade e segurança aplicado a um diff ou módulo. Use quando o agent precisar revisar código (próprio ou de terceiros) antes de aceitar ou abrir PR.
---

# Skill: Quality & Security Reviewer

> **Invocada por** [`sdd-reviewer`](../../agents/sdd-reviewer.agent.md) após os 3 eixos de conformidade. Pode ser usada pelo [`sdd-implementer`](../../agents/sdd-implementer.agent.md) como auto-revisão.

Onde o reviewer pergunta *"o código corresponde à spec?"*, esta skill pergunta *"o código está seguro e bem feito?"*.

## Checklist de qualidade

### Aderência arquitetural
- [ ] `domain/` sem `fastapi`/`json`/`pathlib`/`os`?
- [ ] Adapters implementam portas declaradas em `domain/ports/`?
- [ ] Wiring concentrado em `main.py` (variável de módulo, sem `Depends()`)?
- [ ] Frontend sem framework além de Chart.js?
- [ ] CSS do frontend usa apenas tokens/classes do design system (`docs/architecture/UX/`)?

### Aderência ao contrato
- [ ] Status codes batem com [`plan.md`](../../../docs/architecture/plan.md) §4?
- [ ] Body 404 = `{"erro":"CPF não encontrado","cpf":"<cpf>"}` exato?
- [ ] Datas ISO `YYYY-MM-DD`?
- [ ] Valores monetários decimais com ponto, sem símbolo?

### Clareza & simplicidade
- [ ] Sem `TODO` no código?
- [ ] Sem `try/except` engolindo erro silenciosamente?
- [ ] Sem abstração com 1 único cliente (prematura)?
- [ ] Sem código duplicado em 3+ lugares?

## Checklist de segurança (OWASP)

### Entrada
- [ ] CPF validado como string de 11 dígitos antes de virar path?
- [ ] Path traversal: rejeita `..` e `/` em `cpf`?
- [ ] Datas parseadas como `date`, não `str`?

### Saída
- [ ] Erros **não** vazam stacktrace, paths absolutos, detalhes de storage?
- [ ] Logs sem dados sensíveis em texto puro?

### Frontend
- [ ] Conteúdo dinâmico via `textContent` (não `innerHTML += string`)?
- [ ] CORS restrito a `http://localhost:8080`, não `*`?

### Dependências
- [ ] Toda lib justificada por ADR/task?
- [ ] Versões pinadas (`fastapi==0.110.0`, não `>=0.100`)?

## Formato da resposta

```
✅ Aprovações
- <ponto positivo concreto>

⚠️ Riscos
1. [ALTO] <problema> — <onde> — <como corrigir>
2. [MÉDIO] ...

📋 Veredito: BLOQUEIA | Aprovado com ressalvas | Aprovado
```

Se nada material, responda exatamente:
> *"Revisei e não encontrei problemas significativos. Aprovado."*

Não invente itens fracos para parecer útil.

## Referências

- [`.github/docs/coding-guidelines.md`](../../docs/coding-guidelines.md)
- [`docs/architecture/plan.md`](../../../docs/architecture/plan.md) §4
- ADRs em `docs/architecture/decisions/`
