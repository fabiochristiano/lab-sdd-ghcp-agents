# Stack do Backend

**Status**: Aceito  
**Data**: 2026-05-04

## Contexto

A modernização da jornada do investidor exige expor a regra de negócio hoje encapsulada na CLI legada como uma **API REST**. Nesta primeira release, a API serve dois endpoints (Home e Extrato), consumindo um snapshot curado de dados de homologação. A integração com os sistemas internos definitivos será tratada em release subsequente.

O time mantenedor é o mesmo que opera o legado Python, e a release seguinte ainda exigirá evolução incremental dos contratos. A escolha de stack precisa equilibrar continuidade com o time atual, qualidade dos contratos expostos e custo de manutenção.

## Prioridades e Requisitos (ordenados)

1. **Continuidade com o legado** — A regra de negócio atual está em Python. Manter a linguagem reduz custo de migração de conhecimento e elimina retrabalho de tradução.
2. **Contratos explícitos e auto-documentados** — A API será consumida por múltiplos canais (Web, futuramente mobile e parceiros). É mandatório expor documentação navegável (OpenAPI) sem código adicional.
3. **Validação automática de payloads** — Para garantir aderência entre specs e implementação, o framework deve validar request/response contra modelos tipados.
4. **Maturidade e ecossistema** — Bibliotecas estáveis para servidor ASGI/WSGI, testes, observabilidade e integração com Python moderno.
5. **Baixo boilerplate** — Reduzir código de infraestrutura permite o time focar em domínio.

## Opções consideradas

### Opção 1: Python + FastAPI

Framework assíncrono moderno, com tipagem via Pydantic e geração automática de OpenAPI/Swagger.

**Avaliação contra prioridades**:
- **Continuidade com legado**: mesma linguagem do legado. ✅
- **Contratos auto-documentados**: Swagger UI em `/docs` sem código adicional. ✅
- **Validação automática**: Pydantic valida request/response automaticamente. ✅
- **Maturidade e ecossistema**: framework estabelecido, com Uvicorn como servidor ASGI maduro. ✅
- **Baixo boilerplate**: rotas declarativas com tipos. ✅

### Opção 2: Python + Flask

Framework minimalista, maduro e amplamente conhecido.

**Avaliação contra prioridades**:
- **Continuidade com legado**: ✅
- **Contratos auto-documentados**: requer extensões (flask-smorest, apispec). ❌
- **Validação automática**: precisa escrever schemas com Marshmallow ou similar. ❌
- **Maturidade e ecossistema**: ✅
- **Baixo boilerplate**: razoável, mas mais código manual de validação. ⚠️

### Opção 3: Node.js + Express

Framework popular para APIs REST.

**Avaliação contra prioridades**:
- **Continuidade com legado**: troca de linguagem; introduz custo de manutenção paralela. ❌
- **Contratos auto-documentados**: requer middleware extra (Swagger UI Express). ⚠️
- **Validação automática**: requer biblioteca extra (Joi, zod). ⚠️
- **Maturidade e ecossistema**: ✅
- **Baixo boilerplate**: ✅

### Opção 4: Java + Spring Boot

Framework robusto para APIs corporativas.

**Avaliação contra prioridades**:
- **Continuidade com legado**: ❌ troca de linguagem e de plataforma de execução.
- **Contratos auto-documentados**: ✅ via springdoc-openapi.
- **Validação automática**: ✅ via Bean Validation.
- **Maturidade e ecossistema**: ✅
- **Baixo boilerplate**: ❌ configuração e startup mais pesados para o escopo desta release.

## Decisão

**Python + FastAPI**. Atende todas as prioridades, com destaque para continuidade com o time/legado e auto-documentação dos contratos. A documentação OpenAPI gerada automaticamente reforça a disciplina de "contratos antes de código" e fornece artefato consumível pelos times de canais (Web, mobile, parceiros) sem trabalho adicional.

## Notas de Implementação

- Servir com `uvicorn` (`uvicorn app.main:app --reload --port 8000`).
- Habilitar `CORSMiddleware` permitindo as origens dos canais consumidores em homologação (ex.: `http://localhost:8080` para o portal local).
- Modelos Pydantic devem espelhar os payloads definidos em [docs/architecture/plan.md](../plan.md) (seção "Contratos da API") e nas specs de feature.
- Logs estruturados (JSON) desde a primeira release para integração futura com observabilidade interna.

## Referências

- https://fastapi.tiangolo.com/
- https://docs.pydantic.dev/
