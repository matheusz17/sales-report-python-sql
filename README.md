# Relatório de Vendas — E-commerce (Python + SQL)

Script Python que lê um CSV de pedidos, carrega os dados em **PostgreSQL** e gera um relatório de vendas com consultas SQL puras — sem uso de ORM ou bibliotecas de análise.

## O que o projeto faz

1. Lê o arquivo `data/vendas.csv` com os pedidos
2. Cria o banco e a tabela no PostgreSQL automaticamente
3. Carrega os dados via `INSERT` em lote
4. Executa consultas SQL para gerar o relatório:
   - Resumo geral (receita total, ticket médio, total de pedidos)
   - Top 5 produtos mais vendidos
   - Receita por categoria com participação percentual
   - Evolução de receita mês a mês
5. Exibe o relatório no terminal e exporta os resultados em `.csv` na pasta `/outputs`

## Stack

| Ferramenta    | Uso                                    |
|---------------|----------------------------------------|
| Python 3.11   | Linguagem principal                    |
| PostgreSQL    | Banco de dados relacional              |
| psycopg2      | Driver de conexão Python → PostgreSQL  |
| python-dotenv | Variáveis de ambiente                  |
| SQL puro      | Todas as consultas e agregações        |

## Estrutura do projeto

```
sales-report-python-sql/
├── data/
│   └── vendas.csv          # Dados de entrada (pedidos simulados)
├── outputs/                # CSVs gerados pelo relatório (não versionados)
├── sql/
│   ├── schema.sql          # Criação da tabela vendas
│   └── queries.sql         # Consultas SQL utilizadas no relatório
├── src/
│   ├── database.py         # Conexão e setup do banco
│   ├── load_data.py        # Leitura do CSV e carga no PostgreSQL
│   ├── report.py           # Consultas SQL e geração do relatório
│   └── main.py             # Ponto de entrada
├── .env.example
├── .gitignore
└── requirements.txt
```

## Como rodar

### 1. Clone o repositório

```bash
git clone https://github.com/matheusz17/sales-report-python-sql.git
cd sales-report-python-sql
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure o banco de dados

```bash
cp .env.example .env
# Edite o .env com suas credenciais do PostgreSQL
```

### 4. Execute

```bash
python src/main.py
```

## Exemplo de saída

```
=== Relatório de Vendas — E-commerce ===

[1/3] Configurando banco de dados...
[2/3] Carregando dados do CSV... 30 registros carregados.
[3/3] Gerando relatório...

────────────────────────────────────────────────────────────
  RESUMO GERAL
────────────────────────────────────────────────────────────
  TOTAL_PEDIDOS    TOTAL_UNIDADES   RECEITA_TOTAL    TICKET_MEDIO
  --------------   --------------   --------------   --------------
  30               82               R$ 68.432,10     R$ 2.281,07

────────────────────────────────────────────────────────────
  TOP 5 PRODUTOS MAIS VENDIDOS
────────────────────────────────────────────────────────────
  ...

  Relatório concluído. Arquivos salvos em /outputs.
```
