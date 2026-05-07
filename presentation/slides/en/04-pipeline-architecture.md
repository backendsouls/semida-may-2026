# Medallion Architecture

**Incremental Data Quality**

- Data moves through layers, getting cleaner at each step.
- **Layers**:
    - **Bronze**: Raw data capture
    - **Silver**: Clean and refined "Source of Truth"
    - **Gold**: Aggregated data according to the business

--

# Pipeline Architecture
## The Medallion Data Flow

- The goal is to deliver high-quality **Batch and Streaming** data to business users
- This delivery is done via incremental refinement through layers and the use of **Delta Lake** in each layer

--

## Pipeline Overview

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
<div id="governance-bar">Metadata and Governance Layer</div>
</div>

--

# The Bronze Layer

**The Historical Heart of the Lakehouse**

- Faithful capture of source data without transformations with zero data loss
- If the process fails, Delta Lake prevents partial or corrupted files from reaching the layer
- Transforms raw and unstructured data into transactional Parquet tables, ready for queries

--

# The Silver Layer
**The Refined Source of Truth**

- Transforms raw data from Bronze into a clean view, applying data cleaning
- Uses the power of Parquet to read only essential columns during processing
- Implements schema enforcement to ensure inconsistent data does not advance

--

# The Gold Layer
**Polished Gold for Business Decisions**

- Final layer optimized for reading and business modeling
- Transforms complex data into simplified and pre-aggregated views (e.g., Sales by Region and Day), providing clear answers for massive data volumes

--

## Integrity Cycle
**End-to-End Reliability**

- **Bronze**: ACID ensures raw data is always consistent
- **Silver**: Columnar format ensures transformations are fast
- **Gold**: Schema Enforcement ensures stability for the consumer
