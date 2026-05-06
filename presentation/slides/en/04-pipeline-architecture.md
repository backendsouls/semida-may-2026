# Medallion Architecture
**Incremental Data Quality**

- A design pattern used to organize data in a Lakehouse.
- Data moves through layers, getting cleaner at each step.
- **Layers**:
    - **Bronze**: Raw data capture.
    - **Silver**: Cleaned and Refined "Source of Truth".
    - **Gold**: Aggregated business performance data.
- **Goal**: Improved reliability and governance across the data lifecycle.

--

# Pipeline Architecture
## The Medallion Data Flow

- **Ingestion**: Batch and Streaming.
- **Processing**: Delta Lake Transaction Log.
- **Quality**: Incremental refinement through layers.
- **Delivery**: High-quality data for business consumers.

--

## Data Pipeline Overview

<div id="medallion-html-container" class="medallion-grid">
<div id="medallion-main-row">
<div id="sources-box" class="arch-box">
<span class="box-label">Sources</span>
<div class="dot-container">
<div class="source-dot"></div>
<div class="source-dot"></div>
<div class="source-dot"></div>
</div>
</div>
<div class="arrow">→</div>
<div id="medallion-tiers">
<div id="bronze-tier" class="tier-circle bronze">Bronze</div>
<div class="arrow-small">→</div>
<div id="silver-tier" class="tier-circle silver">Silver</div>
<div class="arrow-small">→</div>
<div id="gold-tier" class="tier-circle gold">Gold</div>
</div>
<div class="arrow">→</div>
<div id="consumers-box" class="arch-box">
<span class="box-label">Consumers</span>
<div class="rect-container">
<div class="consumer-rect"></div>
<div class="consumer-rect"></div>
<div class="consumer-rect"></div>
</div>
</div>
</div>
<div id="governance-bar">Metadata & Governance Layer</div>
</div>

--

# The Bronze Layer
**The Raw Landing Zone**

- **Goal**: Maintain a high-fidelity history of source data.
- **Format**: Parquet with Delta Lake metadata.
- **Operations**: Append-only ingestion, raw data capture.
- **Philosophy**: No data loss; keep it as-is.

--

## Bronze Dynamics
**Transactional Reliability**

- **Problem**: Crashed ingestion jobs leave corrupt partial files.
- **The Solution**: Delta's **ACID Transactions** ensure "all or nothing" ingestion.
- **Efficiency**: Data is immediately stored in **Parquet**, ready for high-speed downstream reading.

--

## Bronze Example
**Log Ingestion**

- **Source**: 1,000 JSON files from an API.
- **Action**: A Spark job reads the JSON and writes to the Bronze table.
- **Result**: You have a historical record of the exact JSON received, but now in a queryable, transactional table.

--

# The Silver Layer
**The Source of Truth**

- **Goal**: Provide a clean, consistent, and joined view of data.
- **Operations**: Deduplication, schema enforcement, and cleaning.
- **Integrity**: Quality gates to filter out "bad" data.
- **Usage**: The primary layer for Data Science and ad-hoc analysis.

--

## Silver Dynamics
**Columnar Efficiency**

- **Problem**: Processing billions of rows for cleaning is slow and expensive.
- **The Solution**: **Parquet** allows reading only the columns needed (e.g., `user_id`, `timestamp`) for deduplication.
- **Benefit**: 60-80% reduction in I/O costs during complex transformations.

--

## Silver Example
**Customer Deduplication**

- **Input**: Bronze table with multiple updates for the same User ID.
- **Action**: Filter out nulls, convert "2024/01/01" to standard date format, and keep only the latest record.
- **Result**: A reliable "Customer" table where each user appears exactly once.

--

# The Gold Layer
**The Presentation Layer**

- **Goal**: Optimized for read performance and business logic.
- **Structure**: Modeled as Star Schemas or flattened "Business" tables.
- **Consumers**: PowerBI, Tableau, and Executive Dashboards.
- **Reliability**: Schema Enforcement ensures BI tools never break.

--

## Gold Dynamics
**Performance at Scale**

- **Problem**: Dashboards need sub-second responses on massive datasets.
- **The Solution**: **Delta Lake** metadata (Z-Ordering) + **Parquet** (Columnar Scan).
- **Benefit**: The engine skips irrelevant files entirely, scanning only the exact data required for the report.

--

## Gold Example
**Daily Sales Dashboard**

- **Input**: Silver "Orders" and "Products" tables.
- **Action**: Join tables and aggregate by `region` and `day`.
- **Result**: A compact, highly optimized table that serves a "Sales by Region" chart in PowerBI instantly.

--

## The Integrity Lifecycle
**End-to-End Reliability**

1. **Bronze**: ACID ensures raw data is always consistent.
2. **Silver**: Columnar storage ensures transformations are fast.
3. **Gold**: Schema Enforcement ensures BI stability.
- **Conclusion**: The speed of a Warehouse with the flexibility of a Data Lake.
