# Dinâmica Medallion
## Impulsionando o Lakehouse

A mágica acontece quando combinamos a **Arquitetura Medallion**, o **Delta Lake** e os arquivos **Parquet** em um motor único e coeso.

- **Armazenamento**: O Parquet fornece a eficiência física.
- **Lógica**: O Delta Lake fornece a confiabilidade transacional.
- **Estrutura**: A Medallion fornece o plano organizacional.

---

## Bronze: Ingestão Transacional
**Pouso Seguro para Dados Brutos**

- **O Problema**: Falhas em jobs de ingestão geralmente deixam arquivos "parciais" que corrompem as análises.
- **A Solução Delta**: Usando **Transações ACID**, a ingestão é "tudo ou nada". Se um lote de 10GB falha aos 9GB, o Delta reverte e a camada Bronze permanece limpa.
- **Armazenamento**: Os dados são gravados em arquivos **Parquet** compactados imediatamente, prontos para processamento eficiente.

---

## Silver: Transformação Colunar
**Eficiência no Refinamento**

- **O Problema**: Limpar e unir bilhões de linhas consome muitos recursos.
- **A Vantagem Parquet**: Durante o processamento na Silver, lemos apenas as **Colunas** específicas necessárias para a limpeza (ex: apenas IDs e Timestamps).
- **O Resultado**: Redução de 60-80% no I/O em comparação ao processamento de arquivos CSV ou JSON brutos.

---

## Gold: Apresentação Otimizada
**Pronto para a Velocidade do Negócio**

- **O Problema**: Usuários de negócio precisam de respostas em sub-segundos para Dashboards.
- **A Dupla Dinâmica**:
    - O **Delta Lake** fornece metadados de "Z-Ordering" e "Data Skipping".
    - O **Parquet** fornece a varredura columnar ultrarrápida.
- **O Resultado**: Analistas consultam a camada Gold e tocam apenas nas fatias de dados relevantes para seu relatório.

---

## O Ciclo de Integridade
**Confiabilidade de Ponta a Ponta**

1. **Bronze**: O ACID garante que os dados brutos sejam sempre consistentes.
2. **Silver**: O Parquet garante que as transformações sejam rápidas e econômicas.
3. **Gold**: O Schema Enforcement garante que as ferramentas de BI nunca quebrem.
- **Conclusão**: Você obtém a performance de um Warehouse com a flexibilidade de um Data Lake.
