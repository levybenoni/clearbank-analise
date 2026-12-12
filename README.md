# ClearBank - Análise Financeira com Python

Notebook em Python que analisa o histórico de transações da ClearBank, uma fintech fictícia. Ele lê um arquivo CSV de transações bancárias, descarta as linhas inválidas, calcula métricas financeiras por mês, sinaliza transações suspeitas e exporta o resultado em JSON.

Projeto do desafio final de Python da disciplina Análise de Dados e Inteligência de Negócios com IA.

## Como executar

1. Abra o arquivo `desafio-final.ipynb` no Google Colab ou no Jupyter Notebook (Python 3.10 ou superior).
2. Deixe o arquivo `transacoes.csv` na mesma pasta do notebook. O arquivo usado nos testes está neste repositório. No Colab, envie o arquivo pelo painel de arquivos (ícone de pasta na lateral esquerda).
3. Execute todas as células em ordem.

O `transacoes.csv` precisa ter estas colunas:

```
id,data,cliente_id,tipo,valor,descricao,categoria
```

Para rodar fora do Colab, instale as bibliotecas usadas nas partes opcionais:

```
pip install pandas matplotlib
```

## O que o notebook gera

- Resumo da limpeza: total de linhas lidas, válidas e inválidas.
- Relatório mensal no terminal: quantidade de transações, total de crédito, total de débito, saldo, média, maior e menor valor de cada mês.
- Lista de transações suspeitas (valor acima de R$ 10.000,00).
- `relatorio.json`: o relatório completo em JSON.
- `analise_pandas.py`: a mesma análise feita com pandas, comparada com a solução nativa.
- `grafico.png`: gráfico de barras com o saldo de cada mês.

## Arquivos

| Arquivo | Descrição |
|---|---|
| `desafio-final.ipynb` | Notebook com o código e as saídas salvas |
| `transacoes.csv` | Arquivo de transações usado nos testes (22 linhas válidas e 5 inválidas) |
| `analise_pandas.py` | Versão da análise com pandas (gerada pelo notebook) |
| `grafico.png` | Gráfico do saldo mensal (gerado pelo notebook) |

![Saldo mensal](grafico.png)
