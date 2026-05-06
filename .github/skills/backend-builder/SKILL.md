---
name: backend-builder
description: Guia de construção de backend Python+FastAPI seguindo arquitetura hexagonal (porta + adapters). Use quando a task envolver criar/alterar código de um backend hexagonal — modelos de domínio, portas, adapters e rotas FastAPI. Skill é agnóstica ao projeto; consulte `docs/architecture/plan.md` e ADRs do repositório para decisões específicas (estrutura de pastas, wiring/DI, contratos, padrão de erros).
---

# Skill: Backend Builder

Playbook **agnóstico ao projeto** para backends Python+FastAPI hexagonais.

## Antes de começar — leia o plan do projeto

Esta skill ensina **o método**. As decisões específicas do repositório (layout exato de pastas, se há `adapters/inbound/` ou rotas em `main.py`, padrão de DI, formato do erro 404, base URL) vivem em:

- [`docs/architecture/plan.md`](../../../docs/architecture/plan.md) — estrutura, contratos, convenções de implementação
- [`docs/architecture/decisions/`](../../../docs/architecture/decisions/) — ADRs com a justificativa
- `docs/3-features/<feature>/spec.md` — escopo e DoD da task atual

**Em conflito entre esta skill e o plan, o plan vence.** Se o plan não definir algo coberto aqui, siga a recomendação default desta skill.

## Estrutura alvo (consultar `plan.md`)

Backend hexagonal exige **separação rígida de responsabilidades**. O default desta skill é:

```
backend/
├── app/
│   ├── main.py                  # FastAPI app + CORS + wiring + (talvez) rotas
│   ├── domain/
│   │   ├── models/              # Pydantic v2; um arquivo por agregado
│   │   └── ports/               # ABCs com @abstractmethod
│   └── adapters/
│       ├── outbound/            # implementações das portas (DB, FS, HTTP, …)
│       └── inbound/             # opcional: APIRouter por recurso
└── requirements.txt
```

> O plan do projeto pode optar por colocar rotas direto em `main.py` (poucos endpoints) **ou** subdividir em `adapters/inbound/api/`. Confirme qual é a regra antes de criar arquivos.

## Ordem canônica (núcleo → fora)

1. **Modelos do domínio** — `domain/models/<agregado>.py`
   - Pydantic v2 puro. **Sem** `json`, `pathlib`, `os`, `fastapi`.
   - Um arquivo por agregado.
   - `Field(..., description="...")` alimenta o OpenAPI.

2. **Porta** — `domain/ports/<nome>_repository.py`
   - `ABC` com `@abstractmethod`.
   - Pode **crescer incrementalmente** entre features (ex.: F3 declara `get_home`; F4 acrescenta `get_extrato`). Sempre confira o que feature anterior já entregou.
   - Assinaturas usam tipos do domínio + primitivos. Sem tipos de adapter.

3. **Adapter outbound** — `adapters/outbound/<nome>.py`
   - Implementa a porta. **Toda I/O mora aqui.**
   - Retorna **modelos de domínio**, nunca dict cru do storage.
   - Convencione um sentinel para "não encontrado" (default: `None`) e deixe a rota traduzir para HTTP.

4. **Rotas e wiring**
   - Local definido pelo plan (default: `main.py`).
   - Configurar `CORSMiddleware` conforme o plan (origem e métodos permitidos).
   - **Padrão de DI**: o plan decide. Defaults possíveis:
     - **Variável de módulo** — instancia o adapter uma vez no `main.py`, rotas usam direto. Vantagem: simplicidade, sem boilerplate de `Depends`. Use quando há **um único adapter, sem swap em runtime e sem multi-tenancy**.
     - **`Depends(get_repository)`** — fábrica devolve o adapter. Use quando precisar de overrides em testes, múltiplas implementações, ou escopo por request.
   - Quando a porta retornar o sentinel de "não encontrado", traduzir para o status HTTP no formato definido pelo plan (ex.: `JSONResponse(status_code=404, content={...})`).

## Regras invioláveis (independem do projeto)

- `domain/` **não importa** `fastapi`, `json`, `pathlib`, `os`, libs de DB ou HTTP. Se precisar, a abstração está errada.
- Endpoints **não fazem I/O direto**. Sempre via porta.
- Endpoints retornam **modelos Pydantic**, nunca `dict` cru.
- Exceções de negócio são classes específicas (ou sentinels documentados), nunca `Exception` genérica.
- Lib nova em `requirements.txt` exige justificativa em ADR ou task.

## Validação por bloco

| Após criar | Comando |
|------------|---------|
| Modelos | `python -c "from app.domain.models.<agregado> import <Modelo>; print('ok')"` |
| Porta | `python -c "from app.domain.ports.<porta> import <Interface>; print('ok')"` |
| Adapter | Instanciar e ler um caso de teste no REPL |
| Rota | `uvicorn app.main:app --reload` + Swagger `/docs` |

## Anti-padrões

- Importar `json` ou abrir arquivos em `domain/`.
- Misturar `Depends()` e variável de módulo no mesmo projeto — escolha um padrão de DI e seja consistente.
- Helper "genérico" sem responsabilidade clara.
- Retornar `dict` cru em endpoint.
- Cálculo/agregação no backend quando a porta entrega dado pré-pronto (ler o ADR de persistência do projeto).
- Criar `adapters/inbound/api/` quando o plan diz "rotas em `main.py`" (ou vice-versa).

## Referências (consulte ANTES de codar)

- `docs/architecture/plan.md` — estrutura, contratos, convenções de implementação
- `docs/architecture/decisions/` — ADRs do projeto
- `docs/3-features/<feature>/spec.md` — DoD da task atual
