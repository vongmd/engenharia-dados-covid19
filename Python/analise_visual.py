import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Gestão dinâmica de caminhos (Ponto 1 do Grupo)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Datasets"
IMG_DIR = Path(__file__).resolve().parent / "Imagens_Geradas"

# Garantir que a pasta de output existe
IMG_DIR.mkdir(parents=True, exist_ok=True)

# 2. Carregar os dois datasets corrigidos e ponderados
df_paises = pd.read_csv(DATA_DIR / "covid_paises_limpo.csv")
df_global = pd.read_csv(DATA_DIR / "covid_global_limpo.csv")

# Converter datas
df_paises['date'] = pd.to_datetime(df_paises['date'])
df_global['date'] = pd.to_datetime(df_global['date'])

# Ordenar cronologicamente
df_paises = df_paises.sort_values('date')
df_global = df_global.sort_values('date')

# Isolar Portugal e a Referência Mundial Real
pt = df_paises[df_paises['country'] == 'Portugal'].copy()
world = df_global[df_global['country'] == 'World'].copy()

# Aplicar suavização idêntica de 7 dias sobre os Casos por Milhão (Resolve a escala do Gráfico 3.1)
pt['cases_pm_smoothed'] = pt['new_cases_per_million'].rolling(window=7, min_periods=1).mean()
world['cases_pm_smoothed'] = world['new_cases_per_million'].rolling(window=7, min_periods=1).mean()

# =========================================================================
# GRÁFICO 3.1: EVOLUÇÃO TEMPORAL (Normalizado por Milhão e Ponderado)
# =========================================================================
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(pt['date'], pt['cases_pm_smoothed'], label='Portugal (Casos por Milhão)', color='darkred', linewidth=1.5)
ax.plot(world['date'], world['cases_pm_smoothed'], label='Mundo / Referência Global Real (Ponderada)', color='navy', linestyle='--', linewidth=1.2)
ax.set_title('Evolução Temporal da Média Diária de Novos Casos por Milhão de Habitantes', fontsize=12, pad=15)
ax.set_xlabel('Data', fontsize=10)
ax.set_ylabel('Novos Casos por Milhão (Média Móvel de 7 dias)', fontsize=10)
ax.legend(frameon=True)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig(IMG_DIR / 'grafico_3_1.png', dpi=300)
plt.close()

# =========================================================================
# GRÁFICO 3.2: MORTALIDADE ACUMULADA (Com a verdadeira linha de controlo)
# =========================================================================
latest_date = df_paises['date'].max()
df_paises_latest = df_paises[df_paises['date'] == latest_date]
df_world_latest = world[world['date'] == latest_date]

pt_mort = df_paises_latest[df_paises_latest['country'] == 'Portugal']['total_deaths_per_million'].values[0]
world_mort = df_world_latest['total_deaths_per_million'].values[0]

data_bar = {
    'Angola': df_paises_latest[df_paises_latest['country'] == 'Angola']['total_deaths_per_million'].values[0],
    'Índia': df_paises_latest[df_paises_latest['country'] == 'India']['total_deaths_per_million'].values[0],
    'Mundo (Média Ponderada)': world_mort,
    'França': df_paises_latest[df_paises_latest['country'] == 'France']['total_deaths_per_million'].values[0],
    'Espanha': df_paises_latest[df_paises_latest['country'] == 'Spain']['total_deaths_per_million'].values[0],
    'Portugal': pt_mort,
    'Brasil': df_paises_latest[df_paises_latest['country'] == 'Brazil']['total_deaths_per_million'].values[0],
    'Estados Unidos': df_paises_latest[df_paises_latest['country'] == 'United States']['total_deaths_per_million'].values[0]
}
sorted_data = dict(sorted(data_bar.items(), key=lambda item: item[1]))

fig, ax = plt.subplots(figsize=(10, 5))
colors = ['darkred' if k == 'Portugal' else 'navy' if k == 'Mundo (Média Ponderada)' else 'steelblue' for k in sorted_data.keys()]
bars = ax.barh(list(sorted_data.keys()), list(sorted_data.values()), color=colors, alpha=0.85)

for bar in bars:
    width = bar.get_width()
    ax.text(width + 50, bar.get_y() + bar.get_height()/2, f'{width:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'), va='center', ha='left', fontsize=9)

ax.set_title('Impacto Acumulado da Mortalidade por Milhão de Habitantes', fontsize=12, pad=15)
ax.set_xlabel('Óbitos Totais por Milhão de Habitantes', fontsize=10)
ax.grid(True, axis='x', linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig(IMG_DIR / 'grafico_3_2.png', dpi=300)
plt.close()

# =========================================================================
# GRÁFICO 3.3: EVOLUÇÃO DO CFR (Filtro de Estabilização - Ponto 4 do Grupo)
# =========================================================================
# Filtramos a instabilidade inicial exigindo que o acumulado seja >= 1000 casos
pt_stable = pt[pt['total_cases'] >= 1000]
world_stable = world[world['total_cases'] >= 1000]

fig, ax = plt.subplots(figsize=(10, 5))
ax.fill_between(pt_stable['date'], pt_stable['cfr'], color='darkorange', alpha=0.35, label='Portugal (CFR %)')
ax.fill_between(world_stable['date'], world_stable['cfr'], color='navy', alpha=0.15, label='Mundo / CFR Global Real (%)')
ax.plot(pt_stable['date'], pt_stable['cfr'], color='darkorange', linewidth=1.5)
ax.plot(world_stable['date'], world_stable['cfr'], color='navy', linewidth=1.2, linestyle=':')
ax.set_title('Evolução do Case Fatality Rate (CFR - Taxa de Letalidade %)', fontsize=12, pad=15)
ax.set_xlabel('Data', fontsize=10)
ax.set_ylabel('Taxa de Letalidade (%)', fontsize=10)
ax.set_ylim(0, 10) # Escala Y perfeitamente limpa e interpretável
ax.legend(frameon=True)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig(IMG_DIR / 'grafico_3_3.png', dpi=300)
plt.close()

# =========================================================================
# ELEMENTO 3.4: TABELA ESTATÍSTICA FORMATADA (Padrão Europeu com 2 Decimais)
# =========================================================================
pt_latest_row = df_paises_latest[df_paises_latest['country'] == 'Portugal']
pt_casos = pt_latest_row['total_cases'].values[0]
pt_mortes = pt_latest_row['total_deaths'].values[0]
pt_mort_pm = pt_latest_row['total_deaths_per_million'].values[0]
pt_cfr_val = pt_latest_row['cfr'].values[0]

world_casos = df_world_latest['total_cases'].values[0]
world_mortes = df_world_latest['total_deaths'].values[0]
world_mort_pm = df_world_latest['total_deaths_per_million'].values[0]
world_cfr_val = df_world_latest['cfr'].values[0]

def formatar_estilo_pt(valor):
    string_base = f"{valor:,.2f}"
    partes = string_base.split('.')
    milhares = partes[0].replace(',', '.')
    decimais = partes[1]
    return f"{milhares},{decimais}"

dados_tabela = {
    'Indicador Epidemiológico (Dados Consolidados)': [
        'Casos Confirmados Acumulados', 
        'Óbitos Registados Acumulados', 
        'Óbitos por Milhão de Habitantes', 
        'Taxa de Letalidade Média (CFR %)'
    ],
    'Portugal (Valor Real)': [
        formatar_estilo_pt(pt_casos), 
        formatar_estilo_pt(pt_mortes), 
        formatar_estilo_pt(pt_mort_pm), 
        f"{formatar_estilo_pt(pt_cfr_val)}%"
    ],
    'Mundo / Escala Global (Ponderada)': [
        formatar_estilo_pt(world_casos), 
        formatar_estilo_pt(world_mortes), 
        formatar_estilo_pt(world_mort_pm), 
        f"{formatar_estilo_pt(world_cfr_val)}%"
    ]
}

df_tabela = pd.DataFrame(dados_tabela)

fig, ax = plt.subplots(figsize=(10, 2.5))
ax.axis('off')
ax.axis('tight')

table = ax.table(cellText=df_tabela.values, colLabels=df_tabela.columns, loc='center', cellLoc='center', colWidths=[0.45, 0.27, 0.28])
table.auto_set_font_size(False)
table.set_fontsize(10)  
table.scale(1.0, 1.8)

for (row, col), cell in table.get_celld().items():
    if row == 0:
        cell.set_text_props(weight='bold', color='white')
        cell.set_facecolor('navy')
    elif row > 0 and col == 0:
        cell.set_text_props(weight='bold', horizontalalignment='left')
        cell.set_facecolor('#f2f2f2')
    elif row == 3 and col == 1: 
        cell.set_text_props(weight='bold', color='darkred')

plt.tight_layout()
plt.savefig(IMG_DIR / 'tabela_3_4.png', dpi=300)
plt.close()
print("[SUCESSO] Todos os gráficos e tabelas foram gerados com rigor metodológico!")