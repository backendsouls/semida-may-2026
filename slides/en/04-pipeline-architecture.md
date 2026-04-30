# Pipeline Architecture
## The Medallion Data Flow

- **Ingestion**: Batch and Streaming
- **Processing**: Delta Lake Transaction Log
- **Delivery**: High-quality data for consumers

---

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

---

## The Bronze Layer (Raw)
**The Landing Zone**

- **Goal**: Maintain a high-fidelity history of the source data.
- **Format**: Parquet with Delta Lake metadata.
- **Operation**: Append-only ingestion, often with minimal schema enforcement.
- **Benefit**: Allows for full reprocessing (re-playability) if business logic changes.

--

## The Silver Layer (Refined)
**The Source of Truth**

- **Goal**: Provide a clean, consistent view of the data.
- **Operations**:
    - Schema enforcement and evolution.
    - Data deduplication.
    - Joining disparate data sources.
- **Governance**: Quality gates (Expectations) to filter out "bad" data.

--

## The Gold Layer (Aggregated)
**The Presentation Layer**

- **Goal**: Optimized for read performance and business logic.
- **Structure**: Often modeled as Star Schema or flattened tables.
- **Consumers**: PowerBI, Tableau, ML Models, and Data Analysts.
- **Performance**: Leveraging Z-Ordering and Data Skipping in Delta Lake.
