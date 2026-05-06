# Preliminares
## Conceitos Fundamentais & Tecnologias

- Transações ACID
- Parquet Files
- Delta Lake
- Medallion Architecture

---

# Transações ACID
**A Base da Confiabilidade**

- Uma **transação** é uma unidade lógica de trabalho.
- Garante que uma série de operações seja executada como um **evento único**.
- **A Regra de Ouro**: Ou tudo tem sucesso, ou nada acontece.

--

## O que é uma Transação?
**Sucesso vs. Falha**

- **Commit**: Todas as alterações são salvas permanentemente.
- **Rollback**: Se qualquer parte falhar, o sistema volta ao estado original.
- **Analogia**: Como um botão "Desfazer" que é acionado automaticamente se algo der errado.

--

# Conceitos ACID
**Os Quatro Pilares**

- **A**tomicidade
- **C**onsistência
- **I**solamento
- **D**urabilidade

--

# Atomicidade
**O Princípio "Tudo ou Nada"**

- Cada transação é tratada como uma "unidade" única.
- Não pode ser concluída parcialmente.
- Se uma etapa falhar, a transação **inteira** é cancelada.

--

## Atomicidade: Exemplo
**A Transferência Bancária**

- **Etapa 1**: Debitar R$100 da Conta A.
- **Etapa 2**: Creditar R$100 na Conta B.
- **O Risco**: Se o sistema travar após a Etapa 1, o dinheiro "desaparece".
- **A Solução**: A atomicidade garante que, se a Etapa 2 falhar, a Etapa 1 é desfeita.

--

# Consistência
**Mantendo as Regras**

- Uma transação apenas leva o banco de um **estado válido** para outro.
- Todas as regras pré-definidas (constraints, triggers) devem ser satisfeitas.
- Nenhum dado "ilegal" pode persistir.

--

## Consistência: Exemplo
**Regras de Integridade**

- **Regra**: Todo Pedido deve ter um ID de Cliente válido.
- **Transação**: Tentar inserir um Pedido com um ID inexistente.
- **Resultado**: O banco rejeita a transação para manter os dados válidos.

--

# Isolamento
**Segurança em Concorrência**

- Como a integridade da transação é visível para outros.
- Transações são executadas como se fossem as **únicas** rodando.
- Evita que usuários simultâneos vejam dados "pela metade".

--

## Isolamento: Exemplo
**Comprando um Ingresso**

- Duas pessoas clicam em "Comprar" para o **último ingresso** ao mesmo tempo.
- O **Isolamento** garante que apenas uma transação tenha sucesso.
- A segunda pessoa só vê o resultado após a primeira terminar.

--

# Durabilidade
**Sucesso Permanente**

- Uma vez confirmada (commit), a transação permanece gravada.
- Mesmo que a energia caia ou o sistema trave.
- As alterações são escritas em armazenamento **não volátil**.

--

## Durabilidade: Exemplo
**A Mensagem de "Sucesso"**

- Você recebe a tela de "Pagamento Bem-sucedido".
- O servidor cai um milissegundo depois.
- A **Durabilidade** garante que seu pagamento ainda esteja registrado quando o sistema reiniciar.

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

## Parquet: Comprimindo Dados
**Fazendo Mais com Menos**

- Como as colunas guardam o mesmo tipo de dado, elas comprimem extremamente bem.
- **Snappy/GZIP**: Algoritmos especializados reduzem o espaço em até 75%.
- **Economia**: Menores custos de storage e transferências de rede mais rápidas.

--

## Parquet: Data Skipping
**Não leia o que você não precisa**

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
