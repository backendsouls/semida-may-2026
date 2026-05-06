# Preliminares
## Conceitos Fundamentais & Tecnologias

- Transações ACID
- Parquet Files
- Delta Lake
- Medallion Architecture

---

# Transações ACID

## O que é uma Transação?

Uma **transação** é uma unidade lógica de trabalho que garante que uma série de operações seja executada como um evento único.

- **Sucesso**: Tudo é confirmado (Commit).
- **Falha**: Nada é aplicado (Rollback).
- **Objetivo**: Manter a integridade e a consistência dos dados.

--

# Conceitos ACID

- **Atomicidade**: As transações são "tudo ou nada"; se uma parte falhar, toda a transação falha.
- **Consistência**: As transações levam o banco de dados de um estado válido para outro, mantendo todas as regras.
- **Isolamento**: Transações simultâneas são executadas como se fossem as únicas, evitando interferência.
- **Durabilidade**: Uma vez confirmada, a transação permanece gravada mesmo em caso de falha do sistema.

--

# Atomicidade
**O Princípio "Tudo ou Nada"**

Cada transação é tratada como uma "unidade" única, que ou tem sucesso total ou falha totalmente.

**Exemplo**: Em uma transferência bancária, se o dinheiro for debitado da Conta A mas o sistema travar antes de creditar a Conta B, toda a operação é revertida para evitar que o dinheiro "desapareça".

--

# Consistência
**Mantendo as Regras**

Garante que uma transação só pode levar o banco de dados de um estado válido para outro, mantendo todas as regras pré-definidas (constraints, triggers, etc.).

**Exemplo**: Uma regra de banco de dados exige que cada pedido tenha um ID de cliente válido. Se uma transação tentar inserir um pedido com um ID inexistente, o banco de dados a rejeita para manter a integridade dos dados.

--

# Isolamento
**Segurança em Concorrência**

Determina como a integridade da transação é visível para outros usuários e sistemas. As transações são executadas como se fossem sequenciais.

**Exemplo**: Duas pessoas tentam comprar o último ingresso para um show ao mesmo tempo. O isolamento garante que apenas uma transação tenha sucesso e a segunda veja que o ingresso não está mais disponível.

--

# Durabilidade
**Sucesso Permanente**

Garante que, uma vez confirmada a transação, ela permanecerá gravada mesmo em caso de falha do sistema (ex: queda de energia ou crash).

**Exemplo**: Após receber a confirmação de "Pagamento Bem-sucedido", o registro é armazenado em memória não volátil. Mesmo que o servidor caia um segundo depois, seu registro de pagamento está seguro e persistente.

---

## Parquet: Linha vs Coluna
**A Base da Performance**

- **Baseado em Linhas (CSV/JSON)**: Os dados são armazenados registro por registro.
- **Baseado em Colunas (Parquet)**: Os dados são armazenados coluna por coluna.
- **Analogia**: Em vez de ler o livro todo para achar uma palavra, você vai direto na página específica.

--

## Por que o formato colunar importa?
**Eficiência em Escala**

- Consultas analíticas (OLAP) geralmente focam em um subconjunto de colunas.
- **Redução de I/O**: Apenas as colunas solicitadas são buscadas do disco.
- **Eficiência de Memória**: Menos dados para processar significa cálculos mais rápidos.

--

## Parquet: O Exemplo de Vendas
**Visualizando a Diferença**

- **Consulta**: `SELECT SUM(valor) FROM vendas`
- **CSV**: Lê Nome, Data, ID e **Valor** de cada linha.
- **Parquet**: Pula direto para a coluna **Valor** e ignora o resto.

--

## Parquet: Compressão
**Fazendo Mais com Menos**

- Como as colunas guardam o mesmo tipo de dado, elas comprimem extremamente bem.
- **Snappy/GZIP**: Algoritmos especializados reduzem o espaço em até 75%.
- **Economia**: Menores custos de storage e transferências de rede mais rápidas.

--

## Parquet: Data Skipping
**Não leia o que você não precisa**

- Os arquivos contêm **Metadados** com valores Mín/Máx para cada coluna.
- Os arquivos contêm **Metadados** com valores Mín/Máx para cada coluna.
- Se você busca por `ID > 1000`, o motor pula arquivos onde o `ID Máximo` é 500.
- **Impacto**: Aceleração dramática para consultas com filtros.

---

## Delta Lake: O Log de Transações
**O Cérebro da Tabela**

- Cada alteração é gravada em um **log JSON** ordenado.
- Os leitores usam o log para ver um snapshot consistente dos dados.
- **Resultado**: Fim de arquivos corrompidos ou resultados parciais.

--

## Delta Lake: Confiabilidade ACID
**Armazenamento de Nível Corporativo**

- **Atomicidade**: Escritas são "tudo ou nada".
- **Consistência**: Os dados respeitam o esquema esperado.
- **Isolamento**: Leituras e escritas simultâneas não interferem entre si.
- **Durabilidade**: Dados armazenados com segurança na nuvem.

--

## Delta Lake: Time Travel
**O Botão "Desfazer"**

- Você pode consultar o estado de uma tabela em uma versão ou data específica.
- `VERSION AS OF 5`
- `TIMESTAMP AS OF '2024-01-01'`

--

## Time Travel: Casos de Uso
**Por que o versionamento importa?**

- **Auditoria**: Veja exatamente o que mudou e quem mudou.
- **Reprodutibilidade de ML**: Treine modelos na mesma versão dos dados.
- **Rollback**: Recupere instantaneamente de exclusões acidentais.

--

## Delta Lake: Schema Enforcement
**Mantendo o Lago Limpo**

- Rejeita automaticamente dados que não batem com o esquema da tabela.
- Evita o "Data Swamp" (Pântano de Dados) que quebra apps downstream.
- **Segurança**: Suas ferramentas de BI nunca vão quebrar por colunas inesperadas.

--

## Delta Lake: Schema Evolution
**Crescendo com o seu Negócio**

- Requisitos de negócio mudam; suas tabelas também devem mudar.
- Adicione novas colunas com segurança sem reescrever todo o dataset.
- **Flexibilidade**: Evolua o esquema mantendo a compatibilidade.

---

## Medallion Architecture: O Fluxo
**Qualidade Incremental**

- Um padrão de design usado para organizar dados em um Lakehouse.
- Os dados avançam pelas camadas, ficando mais limpos a cada passo.
- **Filosofia**: Não apague; refine.

--

## A Camada Bronze
**Zona de Pouso Bruta**

- **Dados**: "Como estão" nos sistemas de origem.
- **Objetivo**: Capturar tudo com zero perda de dados.
- **Formato**: Geralmente Delta/Parquet com histórico completo.
- **Uso**: Retentativa de lógica ou reprocessamento total.

--

## A Camada Silver
**A Fonte da Verdade**

- **Processamento**: Filtrado, limpo e deduplicado.
- **Integridade**: Esquemas impostos e travas de qualidade.
- **Objetivo**: Uma visão consistente e confiável da empresa.
- **Uso**: Análises ad-hoc e ciência de dados.

--

## A Camada Gold
**A Camada de Apresentação**

- **Processamento**: Altamente agregado e orientado ao negócio.
- **Estrutura**: Geralmente Star Schemas ou tabelas "Silver Bullet".
- **Objetivo**: Performance máxima para BI e Dashboards.
- **Uso**: PowerBI, Tableau e Relatórios Executivos.

--

## Medallion: Rastreabilidade
**Do KPI ao Dado Bruto**

- Você pode rastrear um número em um relatório Gold até sua origem na Bronze.
- **Linhagem**: Entendimento claro de como o dado foi transformado.
- **Confiança**: Alta credibilidade nas métricas de negócio.

--

## Medallion: Governança
**Segurança em Cada Passo**

- Aplique regras de acesso diferentes para cada camada.
- **Exemplo**: Engenheiros veem a Bronze; Analistas a Silver; Diretores a Gold.
- **Compliance**: Mais fácil gerenciar dados sensíveis (LGPD/GDPR).
