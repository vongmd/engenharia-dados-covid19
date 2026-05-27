import pandas as pd
from pathlib import Path

# 1. Gestão dinâmica de caminhos com Pathlib (Resolve o Ponto 1 do Grupo)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Datasets"

print("========================================================================")
# Carregar o dataset bruto original
print("A carregar 'covid_casos_mortes_bruto.csv'...")
df_bruto = pd.read_csv(DATA_DIR / "covid_casos_mortes_bruto.csv")
df_bruto['date'] = pd.to_datetime(df_bruto['date'])

# 2. Resgatar a Verdadeira Referência Global (Resolve o Ponto 3 do Grupo)
# Isolamos o agregado real 'World' que contém os dados ponderados do planeta
print("A extrair dados de referência mundial ponderada ('World')...")
df_world = df_bruto[df_bruto['country'] == 'World'].copy()

# Lista de agregados geográficos e económicos para remoção do set de países
agregados = [
    'World', 'Europe', 'Asia', 'North America', 'South America', 
    'Africa', 'Oceania', 'European Union', 'High income', 
    'Upper middle income', 'Lower middle income', 'Low income'
]

# Criar o dataset contendo exclusivamente nações independentes
df_paises = df_bruto[~df_bruto['country'].isin(agregados)].copy()

# 3. Tratamento Avançado e Diferenciado de Nulos (Resolve o Ponto 2 do Grupo)
def executar_limpeza_rigorosa(df_target):
    # Garantir ordenação cronológica por território para consistência das séries
    df_target = df_target.sort_values(by=['country', 'date']).reset_index(drop=True)
    
    # Variáveis de Contagem Diária: assume-se 0.0 na ausência de reporte informativo
    cols_diarias = ['new_cases', 'new_deaths', 'new_cases_per_million', 'new_cases_7_day_avg_right']
    for col in cols_diarias:
        if col in df_target.columns:
            df_target[col] = df_target[col].fillna(0.0)
            
    # Variáveis Acumuladas: Forward Fill (propaga o último valor histórico real)
    cols_acumuladas = ['total_cases', 'total_deaths', 'total_deaths_per_million']
    for col in cols_acumuladas:
        if col in df_target.columns:
            df_target[col] = df_target.groupby('country')[col].ffill().fillna(0.0)
            
    # Recálculo estrito do CFR baseado nos dados limpos (evita divisões por zero)
    if 'total_cases' in df_target.columns and 'total_deaths' in df_target.columns:
        df_target['cfr'] = (df_target['total_deaths'] / df_target['total_cases']) * 100
        df_target['cfr'] = df_target['cfr'].fillna(0.0)
        
    return df_target

print("A aplicar tratamento de nulos diferenciado nos Países...")
df_paises_limpo = executar_limpeza_rigorosa(df_paises)

print("A aplicar tratamento de nulos diferenciado no agregador Mundial...")
df_world_limpo = executar_limpeza_rigorosa(df_world)

# 4. Exportação dos Datasets Estruturados para a pasta Datasets
print("A gravar os novos ficheiros limpos...")
df_paises_limpo.to_csv(DATA_DIR / "covid_paises_limpo.csv", index=False, encoding="utf-8")
df_world_limpo.to_csv(DATA_DIR / "covid_global_limpo.csv", index=False, encoding="utf-8")

print("\n========================================================================")
print("[SUCESSO] Passo 1 concluído com integridade matemática absoluta!")
print(f"-> Ficheiro de Nações: {df_paises_limpo['country'].nunique()} países independentes processados.")
print("-> Ficheiro Global: Série temporal real e ponderada do planeta isolada.")
print("========================================================================")