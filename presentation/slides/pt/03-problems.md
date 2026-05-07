# Data Swamp Revisitado

## Um deep dive no problema

--

# Falta de Confiabilidade

**O Pesadelo sem ACID**

- Em geral temos um cenário onde um job de escrita falha no meio do caminho
- Arquivos parciais e corrompidos ficam no disco
- Leitores enxergam dados inconsistentes, gerando relatórios errados

--

# Baixa Performance

**O Custo dos Formatos Brutos**

- Analisar Petabytes de **CSV** ou **JSON** é proibitivo
- Não há indexação, nem compressão eficiente
- O sistema precisa ler o arquivo inteiro para achar uma única coluna, causando I/O excessivo

--

# Inconsistência de Dados

**O Problema do Esquema (Schema)**

- Ninguém garante que a coluna "valor" seja sempre um número
- Mudanças inesperadas na fonte quebram pipelines críticos
- O tempo é gasto consertando erros em vez de gerando insights

--

# Auditoria Inexistente

**Dificuldade de Histórico**

- Como os dados eram há uma semana?
- Quem alterou este registro específico?
- Em Data Lakes tradicionais, o histórico é perdido ou complexo demais para recuperar

---

## Solução

**Delta Lake + Arquitetura Medallion**

Transformar o caos em um **Lakehouse** confiável:
- Transações ACID
- Formato colunar otimizado (Parquet)
- Delta Lake para controle de eventos
- Refinamento incremental em camadas (Bronze, Silver, Gold)
