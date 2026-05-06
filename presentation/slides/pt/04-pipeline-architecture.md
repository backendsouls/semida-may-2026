# Arquitetura Medallion
**Qualidade de Dados Incremental**

- Um padrão de design usado para organizar dados em um Lakehouse.
- Os dados avançam pelas camadas, ficando mais limpos a cada passo.
- **Camadas**:
    - **Bronze**: Captura de dados brutos.
    - **Silver**: "Fonte da Verdade" limpa e refinada.
    - **Gold**: Dados agregados de performance de negócio.
- **Objetivo**: Confiabilidade e governança aprimoradas em todo o ciclo de vida dos dados.

--

# Arquitetura de Pipeline
## O Fluxo de Dados Medallion

- **Ingestão**: Batch e Streaming.
- **Processamento**: Log de Transações do Delta Lake.
- **Qualidade**: Refinamento incremental através das camadas.
- **Entrega**: Dados de alta qualidade para usuários de negócio.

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
**Zona de Pouso Bruta**

- **Objetivo**: Manter um histórico fiel dos dados de origem.
- **Formato**: Parquet com metadados Delta Lake.
- **Operações**: Ingestão apenas de anexação (append-only), captura de dados brutos.
- **Filosofia**: Zero perda de dados; mantenha "como está".

--

## Dinâmica Bronze
**Confiabilidade Transacional**

- **Problema**: Falhas na ingestão deixam arquivos parciais corrompidos.
- **A Solução**: As **Transações ACID** do Delta garantem ingestão "tudo ou nada".
- **Eficiência**: Dados são gravados em **Parquet** imediatamente, prontos para leitura rápida nas camadas seguintes.

--

## Exemplo Bronze
**Ingestão de Logs**

- **Fonte**: 1.000 arquivos JSON vindos de uma API.
- **Ação**: Um job Spark lê os JSONs e escreve na tabela Bronze.
- **Resultado**: Você tem o registro histórico exato do que foi recebido, mas agora em uma tabela transacional e consultável.

--

# A Camada Silver
**A Fonte da Verdade**

- **Objetivo**: Fornecer uma visão limpa, consistente e unificada.
- **Operações**: Deduplicação, imposição de esquema e limpeza.
- **Integridade**: Portões de qualidade para filtrar dados "ruins".
- **Uso**: Camada principal para Ciência de Dados e análises ad-hoc.

--

## Dinâmica Silver
**Eficiência Colunar**

- **Problema**: Processar bilhões de linhas para limpeza é lento e caro.
- **A Solução**: O **Parquet** permite ler apenas as colunas necessárias (ex: `user_id`, `timestamp`) para a deduplicação.
- **Benefício**: Redução de 60-80% nos custos de I/O durante transformações complexas.

--

## Exemplo Silver
**Deduplicação de Clientes**

- **Entrada**: Tabela Bronze com múltiplas atualizações para o mesmo ID de Usuário.
- **Ação**: Filtrar nulos, converter datas para o formato padrão e manter apenas o registro mais recente.
- **Resultado**: Uma tabela de "Clientes" confiável onde cada usuário aparece exatamente uma vez.

--

# A Camada Gold
**A Camada de Apresentação**

- **Objetivo**: Otimizada para performance de leitura e lógica de negócio.
- **Estrutura**: Modelada em Star Schema ou tabelas de negócio "Silver Bullet".
- **Consumidores**: PowerBI, Tableau e Dashboards Executivos.
- **Confiabilidade**: O Schema Enforcement garante que o BI nunca quebre.

--

## Dinâmica Gold
**Performance em Escala**

- **Problema**: Dashboards precisam de respostas rápidas em datasets massivos.
- **A Solução**: Metadados do **Delta Lake** (Z-Ordering) + **Parquet** (Varredura Colunar).
- **Benefício**: O motor pula arquivos irrelevantes, lendo apenas a fatia exata de dados necessária para o relatório.

--

## Exemplo Gold
**Dashboard de Vendas Diárias**

- **Entrada**: Tabelas Silver de "Pedidos" e "Produtos".
- **Ação**: Unir tabelas e agregar por `regiao` e `dia`.
- **Resultado**: Uma tabela compacta e otimizada que serve um gráfico de "Vendas por Região" no PowerBI instantaneamente.

--

## Ciclo de Integridade
**Confiabilidade de Ponta a Ponta**

1. **Bronze**: O ACID garante que os dados brutos sejam sempre consistentes.
2. **Silver**: O formato colunar garante que as transformações sejam rápidas.
3. **Gold**: O Schema Enforcement garante estabilidade para o BI.
- **Conclusão**: A velocidade de um Warehouse com a flexibilidade de um Data Lake.
