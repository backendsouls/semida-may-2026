# Preliminaries
## Core Concepts & Technologies

- Parquet Files
- Delta Lake
- Medallion Architecture

---

## Parquet Files
**Efficient Columnar Storage**

- **Columnar Format**: Optimized for heavy read workloads and analytical queries.
- **Compression**: High compression ratios (Snappy, GZIP) reducing storage footprint.
- **Schema Storage**: Metadata is stored within the file (self-describing).
- **Efficient I/O**: Only reads the columns required for the query.

--

## Delta Lake
**The Storage Layer for Reliability**

- **ACID Transactions**: Ensures data integrity during concurrent writes.
- **Scalable Metadata**: Handles billions of files using Spark's distributed processing.
- **Unified Batch/Streaming**: The same table can be used for both paradigms.
- **Time Travel**: Access older versions of data for auditing or rollbacks.

--

## Medallion Architecture
**Incremental Data Quality**

- **Bronze (Raw)**: Captures raw data from source systems "as-is".
- **Silver (Cleaned)**: Filtered, joined, and augmented data; the "source of truth".
- **Gold (Aggregated)**: Business-level aggregates ready for BI and Analytics.
