# Fundamental Concepts

- ACID Transactions
- Parquet Files
- Delta Lake

---

# Transactions
**The Foundation of Reliability**

- A **transaction** is a logical unit of work.
- Ensures that a series of operations is executed as a **single event**.

--

## Commit and Rollback 

**Success vs. Failure**

- **Commit**: All changes are permanently saved.
- **Rollback**: If any part fails, the system returns to the original state.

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
- It cannot be partially completed. If a step fails, the **entire** transaction is cancelled.

--

# Consistency
**Maintaining the Rules**

- A transaction always takes the system from one **valid state** to another **valid state**.
- All predefined rules (constraints, triggers) must be satisfied.

--

# Isolation
**Concurrent Safety**

- Transactions are executed in independent contexts (memory, threads).
- Prevents concurrent users from seeing "half-finished" data.

--

# Durability
**Permanent Success**

- Once confirmed (commit), the transaction remains recorded. Changes are written to **non-volatile** storage.

---

## Parquet: Row vs Column
**The Foundation of Performance**

- Column-based files (Parquet) are now stored in a column-partitioned way.

- Unlike CSVs which are row-based, where data is stored with one record per row.

--

## Why does the columnar format matter?
**Efficiency at Scale**

- Analytical queries (OLAP) usually focus on a subset of columns.
- Only requested columns are fetched from disk, thus less data to process which means faster calculations.

--

## Parquet: Compressing Data
**Doing More with Less**

- Since columns store the same type of data, they compress extremely well.
- Specialized algorithms like Snappy reduce space by up to 75%.

--

## Parquet: Data Skipping
**Don't read what you don't need**

- Files contain **Metadata** with Min/Max values for each column.
- If you search for `ID > 1000`, the engine skips files where the `Max ID` is 500.
- Dramatic acceleration for queries with filters.

---

## Delta Lake: The Transaction Log
**The Brain of the Table**

- Every change is recorded in an ordered **JSON log**
- Readers use the log to see a consistent snapshot of data

--

## Delta Lake: Time Travel
**The "Undo" Button**

- You can query the state of a table at a specific version or date
- You can use version `VERSION AS OF 5` or time `TIMESTAMP AS OF '2024-01-01'`

--

## Delta Lake: Schema Enforcement
**Keeping the Lake Clean**

- Automatically rejects data that doesn't match the table schema
- Prevents "Data Swamp" that breaks downstream apps


--

## Delta Lake: Schema Evolution
**Growing with your Business**

- Business requirements change; your tables must change too
- Safely add new columns without rewriting the entire dataset
