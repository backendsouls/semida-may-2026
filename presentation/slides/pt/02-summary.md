# O Problema: Pântano de Dados
**O Caos no Data Lake Tradicional**

- Os Data Lakes tornaram-se repositórios imensos, mas sem estrutura.
- **Resultado**: O "Data Swamp" (Pântano de Dados).
- Os dados entram, mas a confiança desaparece.

--

# Falta de Confiabilidade
**O Pesadelo sem ACID**

- **Cenário**: Um job de escrita falha no meio do caminho.
- **Consequência**: Arquivos parciais e corrompidos ficam no disco.
- Leitores enxergam dados inconsistentes, gerando relatórios errados.

--

# Baixa Performance
**O Custo dos Formatos Brutos**

- Analisar Petabytes de **CSV** ou **JSON** é proibitivo.
- Não há indexação, nem compressão eficiente.
- **I/O Excessivo**: O motor precisa ler o arquivo inteiro para achar uma única coluna.

--

# Inconsistência de Dados
**O Problema do Esquema (Schema)**

- Ninguém garante que a coluna "valor" seja sempre um número.
- Mudanças inesperadas na fonte quebram pipelines críticos.
- O tempo é gasto consertando erros em vez de gerando insights.

--

# Auditoria Inexistente
**Dificuldade de Histórico**

- Como os dados eram há uma semana?
- Quem alterou este registro específico?
- Em Data Lakes tradicionais, o histórico é perdido ou complexo demais para recuperar.

---

## O Objetivo da Solução
**Delta Lake + Arquitetura Medallion**

Transformar o caos em um **Lakehouse** confiável:
1. **Confiabilidade**: Transações ACID (Tudo ou Nada).
2. **Eficiência**: Formato colunar otimizado (Parquet).
3. **Qualidade Incremental**: Refinamento em camadas (Bronze, Silver, Gold).
