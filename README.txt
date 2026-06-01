========================================================================
GUIÃO DE EXECUÇÃO - TRABALHO PRÁTICO (E-ATIVIDADE TÓPICO 3)
========================================================================

Este projeto está organizado de forma a garantir a modularidade e a 
integridade referencial dos dados recolhidos e tratados.

ESTRUTURA DE PASTAS DO PROJETO:
[C:\bi]
 │── Datasets/
 │    └── covid_casos_mortes_limpo.csv   <- Dataset tratado e limpo
 │── Python/
 │    ├── analise_visual.py              <- Script de geração de gráficos
 │    ├── requirements.txt               <- Dependências do sistema
 │    └── Imagens_Geradas/               <- Pasta de output dos gráficos
 └── README.txt                          <- Este ficheiro de instruções

------------------------------------------------------------------------
INSTRUÇÕES DE EXECUÇÃO:
------------------------------------------------------------------------

1. Instalação de Dependências:
   Antes de executar o script, garanta que possui as bibliotecas 
   necessárias instaladas. A partir do terminal, navegue até à pasta 
   'Python' e execute:
   
   pip install -r requirements.txt

2. Geração dos Gráficos e Tabelas Estatísticas:
   Para gerar as componentes visuais que suportam a análise crítica do 
   relatório, navegue até à pasta 'Python' no seu terminal:
   
   cd Python
   python analise_visual.py

3. Resultados:
   O script utiliza a biblioteca 'pathlib' para mapear dinamicamente a 
   localização do CSV na pasta vizinha ('Datasets') e criará 
   automaticamente a subpasta 'Imagens_Geradas' dentro do diretório 
   'Python', guardando aí os ficheiros de imagem (.png) com alta 
   resolução prontos para consulta.
========================================================================
