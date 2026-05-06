# Troubleshooting e Plano B

## Snapshots de fallback

Se você travar em um bloco e quiser pular para o próximo checkpoint sem perder o ritmo da turma, use as branches abaixo. **Disponibilizadas a partir do Bloco 2**, já que o Bloco 1 é apenas setup local (venv, leitura) — não há código para snapshot.

| Branch | Estado |
|--------|--------|
| `step-scaffolding-done` | Final do Bloco 2 (F1 — esqueleto pronto) |
| `step-login-done` | Final do Bloco 3 (F2 — login mock pronto) |
| `step-home-done` | Final do Bloco 4 (F3 — Home pronta) |
| `step-extrato-done` | Final do Bloco 5 (F4 — Extrato pronto) |

PowerShell (Windows):
```powershell
# salvar trabalho atual em branch separado (opcional)
git checkout -b meu-progresso-bloco-X

# pular para o snapshot pronto
git checkout step-scaffolding-done    # final do Bloco 2
git checkout step-login-done          # final do Bloco 3
git checkout step-home-done           # final do Bloco 4
git checkout step-extrato-done        # final do Bloco 5
```

Bash (Linux/macOS/WSL):
```bash
# salvar trabalho atual em branch separado (opcional)
git checkout -b meu-progresso-bloco-X

# pular para o snapshot pronto
git checkout step-scaffolding-done    # final do Bloco 2
git checkout step-login-done          # final do Bloco 3
git checkout step-home-done           # final do Bloco 4
git checkout step-extrato-done        # final do Bloco 5
```

---

## Problemas comuns

### `python` não é reconhecido

- Verifique instalação: https://www.python.org/downloads/
- No Windows, marcar "Add Python to PATH" durante a instalação.
- Tente `py --version` como alternativa.

### Copilot não responde em modo Agent

- Verifique se a extensão GitHub Copilot está atualizada.
- No painel de chat, confirme que o modo selecionado é **Agent** (não Ask/Edit).
- Reinicie o VS Code.

### CORS bloqueando a chamada do frontend

Sintoma: console do navegador mostra `Access to fetch ... has been blocked by CORS policy`.

- Confirme que o backend tem `CORSMiddleware` habilitado para `http://localhost:8080` (ver [ADR 0001](../docs/architecture/decisions/0001-stack-backend.md)).
- Confirme que o frontend está sendo servido por `python -m http.server 8080` (e não aberto direto pelo `file://`).

### Backend retorna 500 ao consultar CPF

- Confirme que `data/<cpf>/home.json` e `data/<cpf>/extrato.json` existem.
- Valide o JSON: `python -m json.tool backend/data/11111111111/home.json` (ou em `legacy/data/...` se ainda não rodou F1).
- Veja o stacktrace no terminal do uvicorn — geralmente é um campo faltando no JSON em relação ao modelo Pydantic.

### Porta 8000 ou 8080 já em uso

PowerShell (Windows):
```powershell
# encontrar quem está usando a porta
Get-NetTCPConnection -LocalPort 8000 | Select-Object OwningProcess
# matar o processo (substitua <PID>)
Stop-Process -Id <PID>
```

Bash (Linux/macOS/WSL):
```bash
# encontrar quem está usando a porta
lsof -i :8000
# matar o processo (substitua <PID>)
kill -9 <PID>
```

Ou simplesmente use outra porta (`--port 8001`) e ajuste `API_BASE` no `app.js`.

### Copilot está gerando código que diverge do contrato

- Refine o prompt **citando o trecho exato** da spec ou ADR.
- Exemplo: *"o response 404 deve seguir exatamente o formato definido em `docs/architecture/plan.md` seção 4.2: `{ "erro": "CPF não encontrado", "cpf": "..." }`"*.
- Se persistir: rejeite a sugestão, simplifique o pedido (1 task por vez) e tente de novo.

### `pip install` falha com erro de SSL/proxy

- Verifique conexão com a rede corporativa.
- Tente: `pip install -r backend/requirements.txt --index-url https://pypi.org/simple/ --trusted-host pypi.org`.

---

## Quando pedir ajuda ao instrutor

- Ambiente não inicializa após 5 min de tentativa
- Copilot Agent não está disponível
- Algum dos checkpoints não passa após 2 tentativas

Não fique mais que 5 min em um único problema. **Use o snapshot e siga.**
