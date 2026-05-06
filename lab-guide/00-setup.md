# Bloco 1 — Setup e Exploração

> **Tempo estimado:** 10 min
> **Pré-requisitos:** ver [`README.md`](README.md#5-pré-requisitos-do-participante)

## Objetivos

- Ter o repositório clonado e o ambiente Python pronto
- Rodar a aplicação legada (CLI) e ver o "antes"
- Navegar pelos artefatos de specs (`docs/`) e entender o cenário de modernização

> **Não geramos código neste bloco.** Backend, frontend, `requirements.txt` e snapshot de dados nascem no Bloco 2 (F1 — Scaffolding). Aqui é só ler, entender e preparar o ambiente.

---

## Passo 1.1 — Clonar e abrir

**PowerShell (Windows):**
```powershell
git clone https://github.com/fabiochristiano/lab-sdd-ghcp-agents.git
cd lab-sdd-ghcp-agents
code .
```

**Bash (Linux/macOS/WSL):**
```bash
git clone https://github.com/fabiochristiano/lab-sdd-ghcp-agents.git
cd lab-sdd-ghcp-agents
code .
```

## Passo 1.2 — Ambiente Python (venv vazio)

Crie e ative um virtualenv. **Não há `pip install` aqui** — `backend/requirements.txt` ainda não existe; ele é gerado no Bloco 2.

**PowerShell (Windows):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Bash (Linux/macOS/WSL):**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Passo 1.3 — Rodar o legado (o "antes")

A CLI legada é Python puro (sem dependências externas).

**PowerShell (Windows):**
```powershell
python legacy/legacy_app.py --cpf 11111111111
python legacy/legacy_app.py --cpf 11111111111 --extrato
```

**Bash (Linux/macOS/WSL):**
```bash
python3 legacy/legacy_app.py --cpf 11111111111
python3 legacy/legacy_app.py --cpf 11111111111 --extrato
```

Você verá uma saída textual no terminal. **Esse é o estado atual da experiência do investidor.** Anote mentalmente: nenhum contrato, nenhuma UI, regra acoplada ao I/O.

> **Snapshot de dados:** os JSONs em `legacy/data/<cpf>/` são o snapshot de homologação que espelha o banco da CLI legada. No Bloco 2 (F1) eles serão copiados para `backend/data/` para servirem o adapter hexagonal.

## Passo 1.4 — Explorar `docs/` e o agent customizado (leitura guiada)

### Antes de abrir os arquivos: a hierarquia SDD

Os artefatos em `docs/` formam uma cadeia. Cada um responde a **uma pergunta** e só existe se o anterior estiver estável.

```
envisioning  →  kickoff  →  ADRs + plan  →  spec(s)  →  tasks
   POR QUÊ       O QUÊ         COMO           DETALHE     FAZER
                (priorizado)
```

| Artefato | Pergunta | Escopo | Vida útil |
|---|---|---|---|
| **envisioning** | Que problema de negócio existe? | Produto inteiro, sem decisão técnica | Toda a release |
| **kickoff** | Quais features entregam essa visão e em que ordem? | Backlog priorizado da release (épicos → features) | Toda a release |
| **ADRs** | Que escolha técnica resolve? Uma por arquivo, imutável. | Decisão pontual com contexto + alternativas | Eterna (acumula histórico) |
| **plan.md** | Como as ADRs se encaixam? | Estrutura, contratos de API, padrões de erro | Evolui com novas ADRs |
| **spec.md** | O que esta feature deve fazer? | Uma feature: RFs, critérios de aceite | Até a feature pronta |
| **tasks.md** | Em que ordem implementar? | Checklist acionável que **referencia** spec/ADR, não duplica | Efêmera |

**Regra de conflito:** ADR > spec > tasks. ADR Aceita não é violada por spec; spec não é contornada por task. Quando a task pede algo fora da spec, é a task que precisa mudar.

**Como o agent usa isso:** o `sdd-implementer` lê na ordem inversa (task → spec → ADR/plan se houver dúvida) e **cita a fonte** na resposta. Sem fonte verificável = invenção, e ele para.

> Esse é o "muro de proteção" do SDD: cada artefato tem **um** propósito. É isso que permite implementar 1 task sem reabrir o produto inteiro.

### Equivalência com backlog tradicional

Cada empresa nomeia as camadas de forma diferente (épico/feature/história/task, initiative/epic/story, etc.). O mapeamento mental é:

| SDD | Equivalente comum em backlog |
|---|---|
| **envisioning** | Initiative / visão da release |
| **kickoff** | Épico priorizado / backlog de release |
| **spec da feature** | Feature / User Story detalhada |
| **tasks.md** | Tasks técnicas executáveis |
| **ADRs + plan** | ❌ sem equivalente direto — costumam virar tribal knowledge ou wiki esquecida |

```
envisioning (visão de negócio)
   │
   └─→ kickoff (épicos + features priorizadas)
          │
          ├─→ spec f1-scaffolding-projeto (feature habilitadora) ──→ tasks
          │
          ├─→ spec f3-consulta-home (feature) ──→ tasks (atividades)
          │
          └─→ spec f4-consulta-extrato (feature) ──→ tasks (atividades)

                ↑                                          ↑
                └────────── ADRs + plan (transversais) ────┘
                            governam decisões técnicas
                            que afetam todas as features
```

A diferença marcante do SDD em relação a "épico → feature → task" puro é justamente **elevar ADRs e plan a artefatos versionados de primeira classe**. Sem eles, a feature vira "implemente do jeito que achar melhor" — e aí o Copilot inventa.

### Leitura na ordem da hierarquia

Abra e leia, **nesta ordem**:

1. [`docs/1-envisioning/modernizacao-jornada-investidor.md`](../docs/1-envisioning/modernizacao-jornada-investidor.md) — entenda o cenário, KPIs e fora-de-escopo
2. [`docs/2-kickoff/modernizacao-jornada-investidor.md`](../docs/2-kickoff/modernizacao-jornada-investidor.md) — épicos, features priorizadas (F1, F2, F3, F4) e ordem de execução
3. [`docs/architecture/plan.md`](../docs/architecture/plan.md) — diagrama, stack, contratos da API
4. [`docs/architecture/decisions/0001-stack-backend.md`](../docs/architecture/decisions/0001-stack-backend.md) — por que FastAPI
5. [`docs/architecture/decisions/0002-persistencia-dados.md`](../docs/architecture/decisions/0002-persistencia-dados.md) — **arquitetura hexagonal e por que JSON nesta release**
6. [`docs/architecture/decisions/0003-stack-frontend.md`](../docs/architecture/decisions/0003-stack-frontend.md) — por que HTML+JS puro
7. [`docs/architecture/decisions/0004-login-mockado.md`](../docs/architecture/decisions/0004-login-mockado.md) — login mockado para alternar perfis
8. [`docs/3-features/f1-scaffolding-projeto/spec.md`](../docs/3-features/f1-scaffolding-projeto/spec.md) — feature habilitadora (esqueleto + healthcheck)
9. [`docs/3-features/f2-login-mock/spec.md`](../docs/3-features/f2-login-mock/spec.md) — porta de entrada autenticada
10. [`docs/3-features/f3-consulta-home/spec.md`](../docs/3-features/f3-consulta-home/spec.md) — primeira feature de negócio (Home)
11. [`docs/3-features/f4-consulta-extrato/spec.md`](../docs/3-features/f4-consulta-extrato/spec.md) — segunda feature de negócio (Extrato)
12. [`.github/agents/sdd-implementer.agent.md`](../.github/agents/sdd-implementer.agent.md) — **o agent customizado** que você vai usar nos próximos blocos


### Ativar o agent no Copilot Chat

1. Abra o painel do Copilot Chat (`Ctrl+Alt+I`).
2. No seletor de modo (canto inferior do chat), escolha **`sdd-implementer`**.
3. Confirme que o nome do modo aparece no chat. Você está pronto.


---

## Checkpoint do Bloco 1

- [ ] `python --version` ≥ 3.11 e venv ativo
- [ ] Repositório clonado e aberto no VS Code
- [ ] CLI legada executa para os 3 CPFs (`11111111111`, `22222222222`, `33333333333`)
- [ ] Você sabe diferenciar F1 (scaffolding), F2 (login), F3 (Home) e F4 (Extrato)
- [ ] O chat mode **`sdd-implementer`** está selecionado no Copilot Chat

> **Travou em algum passo?** Veja [`troubleshooting.md`](troubleshooting.md) (Python, Copilot, portas em uso). O Plano B com snapshots Git só vale a partir do Bloco 2, onde há código gerado.
