# Conceitos Fundamentais

- Transações ACID
- Parquet Files
- Delta Lake

---

# Transações
**A Base da Confiabilidade**

- Uma **transação** é uma unidade lógica de trabalho.
- Garante que uma série de operações seja executada como um **evento único**.

--

## Commit e Rollback 

**Sucesso vs. Falha**

- **Commit**: Todas as alterações são salvas permanentemente.
- **Rollback**: Se qualquer parte falhar, o sistema volta ao estado original.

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
- Não pode ser concluída parcialmente. Se uma etapa falhar, a transação **inteira** é cancelada.

--

# Consistência
**Mantendo as Regras**

- Uma transação sempre leva o sistema de um **estado válido** para outro **estado válido**.
- Todas as regras pré-definidas (constraints, triggers) devem ser satisfeitas.

--

# Isolamento
**Segurança em Concorrência**

- Transações são executadas em contexto (memoria, threads) independentes.
- Evita que usuários simultâneos vejam dados "pela metade".

--

# Durabilidade
**Sucesso Permanente**

- Uma vez confirmada (commit), a transação permanece gravada. As alterações são escritas em armazenamento **não volátil**.

---

## Parquet: Linha vs Coluna
**A Base da Performance**

- Agora arquivos baseados em colunas (Parquet) são armazenados de forma paticionada em colunas.

- Diferentemente dos CSV que são baseado em linhas, onde os dados são armazenados com um registro por linha.

--

## Por que o formato colunar importa?
**Eficiência em Escala**

- Consultas analíticas (OLAP) geralmente focam em um subconjunto de colunas.
- Apenas as colunas solicitadas são buscadas do disco, dessa forma, menos dados para processar que significa cálculos mais rápidos.

--

## Parquet: Comprimindo Dados
**Fazendo Mais com Menos**

- Como as colunas guardam o mesmo tipo de dado, elas comprimem extremamente bem.
- Algoritmos especializados como o Snappy reduzem o espaço em até 75%.

--

## Parquet: Data Skipping
**Não leia o que você não precisa**

- Os arquivos contêm **Metadados** com valores Mín/Máx para cada coluna.
- Se você busca por `ID > 1000`, o motor pula arquivos onde o `ID Máximo` é 500.
- Aceleração dramática para consultas com filtros.

---

## Delta Lake: O Log de Transações
**O Cérebro da Tabela**

- Cada alteração é gravada em um **log JSON** ordenado
- Os leitores usam o log para ver um snapshot consistente dos dados

--

## Delta Lake: Time Travel
**O Botão "Desfazer"**

- Você pode consultar o estado de uma tabela em uma versão ou data específica
- Pode-se usar versão `VERSION AS OF 5` ou tempo `TIMESTAMP AS OF '2024-01-01'`

--

## Delta Lake: Schema Enforcement
**Mantendo o Lago Limpo**

- Rejeita automaticamente dados que não batem com o esquema da tabela
- Evita o "Data Swamp" (Pântano de Dados) que quebra apps downstream


--

## Delta Lake: Schema Evolution
**Crescendo com o seu Negócio**

- Requisitos de negócio mudam; suas tabelas também devem mudar
- Adicione novas colunas com segurança sem reescrever todo o dataset
