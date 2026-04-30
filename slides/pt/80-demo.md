# Demonstração ao Vivo
## Arquitetura Medalhão Aplicada

- **Configuração**: Ambiente Spark com Delta Lake
- **Fluxo de Trabalho**:
    1. Ingestão de CSV/JSON para **Bronze**
    2. Aplicação de Esquema e Limpeza para **Silver**
    3. Materialização de Métricas de Negócio para **Gold**

---

## Demo: Viagem no Tempo & ACID
- Demonstrando uma reversão (rollback) após uma escrita com falha.
- Consultando versões históricas da tabela Silver.
