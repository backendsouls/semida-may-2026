# Preliminares
## Conceitos Fundamentais & Tecnologias

- Parquet Files
- Delta Lake
- Medallion Architecture

---

## Parquet Files
**Armazenamento Colunar Eficiente**

- **Columnar Format**: Otimizado para cargas de leitura pesadas e consultas analíticas.
- **Compressão**: Altas taxas de compressão (Snappy, GZIP), reduzindo o espaço de armazenamento.
- **Armazenamento de Esquema**: Metadados são armazenados dentro do arquivo (self-describing).
- **I/O Eficiente**: Lê apenas as colunas necessárias para a consulta.

--

## Delta Lake
**A Camada de Armazenamento para Confiabilidade**

- **Transações ACID**: Garante a integridade dos dados durante escritas simultâneas.
- **Metadados Escaláveis**: Gerencia bilhões de arquivos usando o processamento distribuído do Spark.
- **Batch/Streaming Unificado**: A mesma tabela pode ser usada para ambos os paradigmas.
- **Time Travel**: Acesse versões anteriores dos dados para auditoria ou reversões.

--

## Medallion Architecture
**Qualidade de Dados Incremental**

- **Bronze (Raw)**: Captura dados brutos dos sistemas de origem "as-is".
- **Silver (Cleaned)**: Dados filtrados, unidos e aumentados; a "Source of Truth".
- **Gold (Aggregated)**: Agregados de nível de negócio prontos para BI e Analytics.
