# Preliminaries
## Core Concepts & Technologies

- ACID Transactions
- Parquet Files
- Delta Lake
- Medallion Architecture

---

# ACID Transactions
**The Foundation of Reliability**

- A **transaction** is a logical unit of work.
- It ensures that a series of operations are executed as a **single event**.
- **The Golden Rule**: Either everything succeeds, or nothing happens.

--

## What is a Transaction?
**Success vs. Failure**

- **Commit**: All changes are permanently saved.
- **Rollback**: If any part fails, the system reverts to the original state.
- **Analogy**: Like an "Undo" button that automatically triggers if something goes wrong.

--

# ACID Concepts
**The Four Pillars**

- **A**tomicity
- **C**onsistency
- **I**solation
- **D**urability

--

# Atomicity
**The "All or Nothing" Principle**

- Each transaction is treated as a single "unit".
- It cannot be partially completed.
- If one step fails, the **entire** transaction is cancelled.

--

## Atomicity: Example
**The Bank Transfer**

- **Step 1**: Debit $100 from Account A.
- **Step 2**: Credit $100 to Account B.
- **The Risk**: If the system crashes after Step 1, money "disappears".
- **The Fix**: Atomicity ensures that if Step 2 fails, Step 1 is undone.

--

# Consistency
**Maintaining the Rules**

- A transaction only moves the database from one **valid state** to another.
- All predefined rules (constraints, triggers) must be satisfied.
- No "illegal" data is allowed to persist.

--

## Consistency: Example
**Data Integrity Rules**

- **Rule**: Every Order must have a valid Customer ID.
- **Transaction**: Try to insert an Order with a non-existent ID.
- **Result**: The database rejects the transaction to keep the data valid.

--

# Isolation
**Concurrent Safety**

- How transaction integrity is visible to others.
- Transactions are executed as if they were the **only ones** running.
- Prevents concurrent users from seeing "half-finished" data.

--

## Isolation: Example
**Buying a Ticket**

- Two people click "Buy" for the **last ticket** at the exact same time.
- **Isolation** ensures that only one transaction succeeds.
- The second person only sees the result after the first one is finished.

--

# Durability
**Permanent Success**

- Once a transaction is committed, it stays committed.
- Even if the power goes out or the system crashes.
- Changes are written to **non-volatile** storage.

--

## Durability: Example
**The "Success" Message**

- You receive a "Payment Successful" screen.
- The server crashes a millisecond later.
- **Durability** guarantees that your payment is still recorded when the system restarts.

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
