# ADR 0001 — Lake em filesystem local com caminho configurável

**Status:** aceito · **Data:** 2026-12-01

## Contexto

O ambiente de desenvolvimento tem 16 GB de RAM, divididos entre o sistema operacional, o WSL2 e os
serviços do projeto (Postgres, Airflow, Spark, Redpanda). O destino final do lake é o Azure Data
Lake Storage Gen2 (Fase 7).

## Opções consideradas

1. **Storage S3-compatível local** (MinIO ou similar): fiel à nuvem, mas adiciona um serviço,
   consumo de memória e configuração de endpoint e credenciais no Spark.
2. **ADLS Gen2 desde o início**: ambiente real, mas gera custo e dependência de internet durante
   todo o desenvolvimento.
3. **Filesystem local**, com a raiz definida pela variável `LAKE_ROOT`.

## Decisão

Opção 3. Nenhum código referencia caminhos fixos: tudo deriva de `LAKE_ROOT`.

## Consequências

- (+) Custo zero e um serviço a menos consumindo RAM.
- (+) A migração para nuvem se resume a trocar `LAKE_ROOT` por uma URI `abfss://` e configurar a
  autenticação.
- (−) O I/O das próximas fases deve usar bibliotecas agnósticas de storage (Spark, fsspec), não
  `pathlib`, que só entende disco local.
- (−) Diferenças do object storage (listagem, consistência, permissões) só serão exercitadas na
  Fase 7.
