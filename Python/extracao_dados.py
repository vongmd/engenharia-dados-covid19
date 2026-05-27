import pandas as pd
from owid.catalog import fetch, search

# 1. Pesquisa de tabelas associadas ao namespace 'covid'
print("A pesquisar as tabelas disponíveis no catálogo da OWID...")
resultados = search(namespace="covid", kind="table")
print("Tabelas encontradas:")
print(resultados)

# 2. Extração da tabela principal de Casos e Mortes
# Utiliza a URI oficial documentada pela OWID
print("\nA descarregar a tabela de casos e mortes...")
tabela_origem = fetch("garden/covid/latest/cases_deaths/cases_deaths")

# 3. Leitura e exibição dos metadados da tabela
print("\n--- METADADOS DA TABELA ---")
print(tabela_origem.metadata)

# 4. Conversão do objeto da OWID para um DataFrame standard do Pandas
# O reset_index() garante que chaves como país (location) e data passem a colunas normais
df_covid = pd.DataFrame(tabela_origem).reset_index()

# 5. Exibição da estrutura inicial dos dados extraídos
print("\n--- ESTRUTURA DOS DADOS (Primeiras 5 linhas) ---")
print(df_covid.head())

# 6. Gravação dos dados brutos num ficheiro CSV local para validação
df_covid.to_csv("covid_casos_mortes_bruto.csv", index=False, encoding="utf-8")
print("\nSucesso: O ficheiro 'covid_casos_mortes_bruto.csv' foi gerado.")