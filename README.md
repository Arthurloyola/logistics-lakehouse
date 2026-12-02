# Logistics Lakehouse

Pipeline de dados ponta a ponta para responder a uma pergunta de negócio:
**quais fatores causam atraso na entrega e qual o impacto do atraso na avaliação do cliente?**

**Fontes:** Olist Brazilian E-commerce (público, anonimizado), APIs públicas (BrasilAPI, BCB/SGS)
e eventos simulados de rastreio de pedidos.

## Arquitetura

```
Fontes (CSV, APIs, eventos)
  → Bronze   dados brutos em Parquet, particionados por data de ingestão
  → Silver   Spark + Delta Lake: limpeza, dedup, tipagem, MERGE
  → Gold     dbt: star schema e métricas no Postgres
  → Consumo  Power BI
Orquestração: Airflow · Qualidade: dbt tests · CI: GitHub Actions · IaC: Terraform
```

## Stack

Python · SQL · Docker · Airflow · PySpark · Delta Lake · dbt · PostgreSQL · Redpanda (Kafka API)
· Terraform · Azure (ADLS Gen2) · GitHub Actions · Power BI

## Como rodar

Pré-requisitos: Docker com Compose v2, Python 3.11+, `make` e Git.
No Windows, clone e rode o projeto **dentro do WSL2** (ex.: `~/projetos`), não em `/mnt/c`.

```bash
cp .env.example .env   # preencha os valores
make setup             # venv, dependências e hooks de pre-commit
make up                # sobe os serviços
make check             # smoke test: Postgres + camadas do lake
```

## Status

- [x] Fase 0 — Fundação
- [ ] Fase 1 — Ingestão batch
- [ ] Fase 2 — Orquestração
- [ ] Fase 3 — Processamento (Spark + Delta)
- [ ] Fase 4 — Modelagem (dbt)
- [ ] Fase 5 — Qualidade e CI/CD
- [ ] Fase 6 — Streaming
- [ ] Fase 7 — Cloud (Azure + Terraform)
- [ ] Fase 8 — Dashboard e documentação final

## Estrutura

```
ingestion/        extração das fontes → bronze          (Fase 1)
orchestration/    DAGs do Airflow                       (Fase 2)
processing/       jobs Spark bronze → silver            (Fase 3)
transform/        projeto dbt silver → gold             (Fase 4)
streaming/        produtor e consumidor de eventos      (Fase 6)
infra/            Terraform                             (Fase 7)
scripts/          utilitários (healthcheck)
sql/init/         scripts de inicialização do Postgres
docs/adr/         decisões de arquitetura
```

## Decisões de arquitetura

Registradas em [`docs/adr/`](docs/adr/).
