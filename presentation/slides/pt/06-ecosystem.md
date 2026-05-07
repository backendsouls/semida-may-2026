# Ecossistema Delta Lake

É um **protocolo aberto** que se conecta com as ferramentas mais populares do ecossistema moderno de dados.

- **Python Nativo**: Pandas, Polars
- **SQL Analítico**: DuckDB

--

# Pandas & Polars
**Acesso Python Nativo**

- Usa a biblioteca `delta-rs` (baseada em Rust)
- **Performance**: Leitura de alta velocidade diretamente para DataFrames
- **Simplicidade**: Perfeito para Cientistas de Dados trabalhando localmente

--

# DuckDB

**Analytics Para Produção**

- O DuckDB pode escanear tabelas Delta diretamente usando a extensão `delta`
- Velocidade colunar (Parquet) + Confiabilidade ACID (Delta) + Poder SQL (DuckDB)
