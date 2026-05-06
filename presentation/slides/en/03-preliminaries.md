# Preliminaries
## Core Concepts & Technologies

- ACID Transactions
- Parquet Files
- Delta Lake
- Medallion Architecture

---

# ACID Transactions

## What is a Transaction?

A **transaction** is a logical unit of work that ensures a series of operations are executed as a single event.

- **Success**: Everything is confirmed (Commit).
- **Failure**: Nothing is applied (Rollback).
- **Goal**: Maintain data integrity and consistency.

--

# ACID Concepts

- **Atomicity**: Transactions are "all or nothing"; if one part fails, the whole transaction fails.
- **Consistency**: Transactions bring the database from one valid state to another, maintaining all rules.
- **Isolation**: Concurrent transactions execute as if they were the only ones, avoiding interference.
- **Durability**: Once a transaction is committed, it remains committed even in the event of a system failure.

--

# Atomicity
**The "All or Nothing" Principle**

Each transaction is treated as a single "unit", which either succeeds completely, or fails completely.

**Example**: In a bank transfer, if the money is debited from Account A but the system crashes before crediting Account B, the entire operation is rolled back to prevent money from "disappearing".

--

# Consistency
**Maintaining the Rules**

Ensures that a transaction can only bring the database from one valid state to another, maintaining all predefined rules (constraints, triggers, etc.).

**Example**: A database rule requires every order to have a valid customer ID. If a transaction tries to insert an order with a non-existent ID, the database rejects it to maintain data integrity.

--

# Isolation
**Concurrent Safety**

Determines how transaction integrity is visible to other users and systems. Transactions are executed as if they were sequential.

**Example**: Two people try to buy the last ticket for a concert at the same time. Isolation ensures that only one transaction succeeds and the second one sees that the ticket is no longer available.

--

# Durability
**Permanent Success**

Guarantees that once a transaction has been committed, it will remain committed even in the case of a system failure (e.g., power outage or crash).

**Example**: After you receive a "Payment Successful" confirmation, the record is stored in non-volatile memory. Even if the server crashes a second later, your payment record is safe and persistent.

---

## Parquet: Row vs Column
**The Foundation of Performance**

- **Row-Based (CSV/JSON)**: Data is stored record by record.
- **Column-Based (Parquet)**: Data is stored column by column.
- **Analogy**: Instead of reading the whole book to find one word, you just look at the specific page.

--

## Why Columnar Matters?
**Efficiency at Scale**

- Analytical queries (OLAP) usually focus on a subset of columns.
- **I/O Reduction**: Only the requested columns are fetched from storage.
- **Memory Efficiency**: Less data to process means faster computations.

--

## Parquet: The Sales Example
**Visualizing the Difference**

- **Query**: `SELECT SUM(amount) FROM sales`
- **CSV**: Reads Name, Date, ID, and **Amount** for every row.
- **Parquet**: Directly jumps to the **Amount** column and ignores the rest.

--

## Parquet: Compression
**Doing More with Less**

- Since columns store the same type of data, they compress extremely well.
- **Snappy/GZIP**: Specialized algorithms reduce the storage footprint by up to 75%.
- **Savings**: Lower cloud storage costs and faster network transfers.

--

## Parquet: Data Skipping
**Don't Read What You Don't Need**

- Files contain **Metadata** with Min/Max values for each column.
- If you search for `ID > 1000`, the engine skips files where `Max ID` is 500.
- **Impact**: Dramatic speedup for filtered queries.

---

## Delta Lake: The Transaction Log
**The Brain of the Table**

- Every change is recorded in an ordered **JSON log**.
- Readers use the log to see a consistent snapshot of the data.
- **Result**: No more corrupted files or partial results from failed jobs.

--

## Delta Lake: ACID Reliability
**Enterprise-Grade Storage**

- **Atomicity**: Writes are "all or nothing".
- **Consistency**: Data matches the expected schema.
- **Isolation**: Concurrent reads/writes don't interfere.
- **Durability**: Data is safely stored in the cloud.

--

## Delta Lake: Time Travel
**The "Undo" Button**

- You can query the state of a table as it was at a specific version or timestamp.
- `VERSION AS OF 5`
- `TIMESTAMP AS OF '2024-01-01'`

--

## Time Travel: Use Cases
**Why Versioning Matters**

- **Auditing**: See exactly what changed and who changed it.
- **ML Reproducibility**: Train models on the exact same data version.
- **Rollback**: Instantly recover from accidental deletions or bad logic.

--

## Delta Lake: Schema Enforcement
**Keeping the Lake Clean**

- Automatically rejects data that doesn't match the table's schema.
- Prevents "Data Swamps" where messy data breaks downstream apps.
- **Safety First**: Your BI tools will never crash due to unexpected columns.

--

## Delta Lake: Schema Evolution
**Growing with Your Business**

- Business requirements change; your tables should too.
- Safely add new columns without rewriting the entire dataset.
- **Flexibility**: Migrate schemas forward while maintaining compatibility.

---

## Medallion Architecture: The Flow
**Incremental Quality**

- A design pattern used to organize data in a Lakehouse.
- Data moves through layers, getting cleaner at each step.
- **Philosophy**: Don't delete; refine.

--

## The Bronze Layer
**The Raw Landing Zone**

- **Data**: "As-is" from the source systems.
- **Goal**: Capture everything with zero data loss.
- **Format**: Usually Delta/Parquet with full history.
- **Usage**: Retrying logic or full reprocessing.

--

## The Silver Layer
**The Source of Truth**

- **Processing**: Filtered, cleaned, and deduplicated.
- **Integrity**: Enforced schemas and data quality gates.
- **Goal**: A consistent, reliable view of the enterprise.
- **Usage**: Ad-hoc analysis and data science.

--

## The Gold Layer
**The Presentation Layer**

- **Processing**: Highly aggregated and business-oriented.
- **Structure**: Often Star Schemas or flattened "Silver Bullet" tables.
- **Goal**: Maximum performance for BI and Dashboards.
- **Usage**: PowerBI, Tableau, and Executive Reports.

--

## Medallion: Traceability
**From KPI to Raw Data**

- You can trace a number in a Gold report back to its origin in Bronze.
- **Lineage**: Clear understanding of how data was transformed.
- **Confidence**: High trust in business metrics.

--

## Medallion: Governance
**Security at Every Step**

- Apply different access rules to each layer.
- **Example**: Only Data Engineers see Bronze; Analysts see Silver; Business users see Gold.
- **Compliance**: Easier to manage PII (Personal Information) across layers.
