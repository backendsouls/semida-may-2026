# Delta Lake: O Ecossistema Aberto

O Delta Lake não é apenas para o Spark. É um **protocolo aberto** que se conecta com as ferramentas mais populares do ecossistema moderno de dados.

- **Python Nativo**: Pandas, Polars.
- **SQL Analítico**: DuckDB

--

# Pandas & Polars
**Acesso Python Nativo**

- Não requer Spark! Use a biblioteca `deltalake` (baseada em Rust).
- **Performance**: Leitura de alta velocidade diretamente para DataFrames.
- **Simplicidade**: Perfeito para Cientistas de Dados trabalhando localmente.
- **Exemplo**:
  ```python
  from deltalake import DeltaTable
  dt = DeltaTable("path/to/table")
  df = dt.to_pandas()
  ```

--

# DuckDB
**Analytics Local Ultrarrápido**

- O DuckDB pode escanear tabelas Delta diretamente usando a extensão `delta`.
- **O Melhor dos Dois Mundos**: Velocidade colunar (Parquet) + Confiabilidade ACID (Delta) + Poder SQL (DuckDB).
- **Caso de Uso**: Análises ad-hoc rápidas diretamente na sua máquina.
- **Exemplo**:
  ```sql
  SELECT * FROM delta_scan('path/to/table') 
  WHERE data > '2024-01-01';
  ```
