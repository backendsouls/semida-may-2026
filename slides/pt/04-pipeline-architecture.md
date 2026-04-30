# Pipeline Architecture
## O Fluxo de Dados Medalhão

- **Ingestão**: Batch e Streaming
- **Processamento**: Log de Transações do Delta Lake
- **Entrega**: Dados de alta qualidade para os consumidores

---

## Visão Geral do Pipeline de Dados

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

## A Camada Bronze (Raw)
**A Landing Zone**

- **Objetivo**: Manter um histórico de alta fidelidade dos dados de origem.
- **Formato**: Parquet com metadados Delta Lake.
- **Operação**: Ingestão apenas de append-only, muitas vezes com aplicação mínima de esquema.
- **Benefício**: Permite o reprocessamento total (re-playability) caso a lógica de negócio mude.

--

## A Camada Silver (Cleaned)
**A Source of Truth**

- **Objetivo**: Fornecer uma visão limpa e consistente dos dados.
- **Operações**:
    - Schema enforcement e evolução.
    - Data deduplication.
    - União de fontes de dados distintas.
- **Governança**: Quality gates (Expectations) para filtrar dados "ruins".

--

## A Camada Gold (Aggregated)
**A Camada de Apresentação**

- **Objetivo**: Otimizada para desempenho de leitura e lógica de negócio.
- **Estrutura**: Frequentemente modelada como Star Schema ou tabelas achatadas.
- **Consumidores**: PowerBI, Tableau, Modelos de ML e Analistas de Dados.
- **Desempenho**: Aproveitando Z-Ordering e Data Skipping no Delta Lake.
