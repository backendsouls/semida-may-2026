# Demonstração ao Vivo
## Medallion Architecture Aplicada

- **Workspace**: Microserviços Python usando `uv`
- **Fonte de Dados**: Logs de Auditoria RBAC (**formato Bunyan**)
- **Serviços**:
    - `source-generator`: Produção de logs RBAC (JSON)
    - `management-service`: Orquestração de workflow (Async/REST)
    - `bronze`, `silver`, `gold`: Processamento de auditoria sequencial
    - `api`: Serviço de métricas de segurança

---

## Fluxo da Demonstração
1. **Gatilho**: `source-generator` cria um log Bunyan e notifica o `management`.
2. **Orquestração**: `management` aciona o serviço `bronze`.
3. **Propagação**: Os dados fluem pela `silver` (limpeza) até a `gold` (agregação de auditoria).
4. **Consumo**: Insights de segurança servidos via `api`.
