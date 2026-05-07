# Arquitetura Medallion

**Qualidade de Dados Incremental**

- Os dados avançam pelas camadas, ficando mais limpos a cada passo.
- **Camadas**:
    - **Bronze**: Captura de dados brutos
    - **Silver**: "Fonte da Verdade" limpa e refinada
    - **Gold**: Dados agregados de acordo com o negócio

--

# Arquitetura de Pipeline
## O Fluxo de Dados Medalhão

- O objetivo é entregar dados em **Batch e Streaming** de alta qualidade para usuários de negócio
- Essa entrega é  feita via refinamento incremental através das camadas e do uso do **Delta Lake** em cada camada

--

## Visão Geral do Pipeline

<div id="medallion-html-container" class="medallion-grid">
<div id="medallion-main-row">
<div id="sources-box" class="arch-box">
<span class="box-label">Fontes</span>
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
<span class="box-label">Consumidores</span>
<div class="rect-container">
<div class="consumer-rect"></div>
<div class="consumer-rect"></div>
<div class="consumer-rect"></div>
</div>
</div>
</div>
<div id="governance-bar">Camada de Metadados e Governança</div>
</div>

--

# A Camada Bronze

**O Coração Histórico do Lakehouse**

- Captura fiel dos dados de origem sem transformações com zero perda de dados
- Se o processo falhar, o Delta Lake evita que arquivos parciais ou corrompidos cheguem à camada
- Transforma dados brutos e desestruturados em tabelas Parquet transacionais, prontas para consultas

--

# A Camada Silver
**A Fonte da Verdade Refinada**

- Transforma os dados brutos da Bronze em uma visão limpa, aplicando limpeza de dados
- Utiliza o poder do Parquet para ler apenas as colunas essenciais durante o processamento
- Implementa a imposição de esquema para garantir que dados inconsistentes não avancem

--

# A Camada Gold
**Ouro Lapidado para Decisões de Negócio**

- Camada final otimizada para leitura e modelagem de negócio
- Transforma dados complexos em visões simplificadas e pré-agregadas (ex: Vendas por Região e Dia), proporcionando respostas claras para volumes massivos de dados

--

## Ciclo de Integridade
**Confiabilidade de Ponta a Ponta**

- **Bronze**: O ACID garante que os dados brutos sejam sempre consistentes
- **Silver**: O formato colunar garante que as transformações sejam rápidas
- **Gold**: O Schema Enforcement garante estabilidade para o consumidor
