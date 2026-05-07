# Delta Lake Ecosystem

It is an **open protocol** that connects with the most popular tools in the modern data ecosystem.

- **Native Python**: Pandas, Polars
- **Analytical SQL**: DuckDB

--

# Pandas & Polars
**Native Python Access**

- Uses the `delta-rs` library (Rust-based)
- **Performance**: High-speed reading directly into DataFrames
- **Simplicity**: Perfect for Data Scientists working locally

--

# DuckDB

**Analytics For Production**

- DuckDB can scan Delta tables directly using the `delta` extension
- Columnar speed (Parquet) + ACID reliability (Delta) + SQL power (DuckDB)
