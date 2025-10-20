# %%
# Bibliotecas
import pandas as pd 



# %%
# LEITURA DOS DADOS

url = "https://portaldeinformacoes.conab.gov.br/downloads/arquivos/SerieHistoricaGraos.txt"

df = pd.read_csv(url, sep=';', encoding='latin1')

df.head()


# %%
# EXPLORAÇÃO DOS DADOS

# resumo do dataframe
df.info() # informa o numero de linhas, colunas e tipos de dados

# %%
print(df.columns) #imprime as colunas do dataframe


# %%
# TRANSFORMAÇÃO DOS DADOS

# dicionário para renomear as colunas
mapa_nomes = {
    'ano_agricola': 'ano_agricola', 
    'dsc_safra_previsao': 'descricao_safra',
    'uf': 'uf',
    'produto': 'produto',
    'id_produto': 'id_produto',
    'area_plantada_mil_ha': 'area_plantada_mil_hectares',
    'producao_mil_t': 'producao_mil_toneladas',
    'produtividade_mil_ha_mil_t': 'produtividade_ton_por_hectare'
}

# renomeando as colunas
df_renomeado = df.rename(columns=mapa_nomes)


colunas_essenciais = [
    'ano_agricola',
    'descricao_safra',
    'uf',
    'produto',
    'id_produto', 
    'area_plantada_mil_hectares',
    'producao_mil_toneladas',
    'produtividade_ton_por_hectare'
]

# selecionando apenas as colunas essenciais
df_limpo = df_renomeado[colunas_essenciais]



# %%
# VERIFICAÇÃO
df_limpo.head() # visualizando as primeiras linhas do dataframe limpo

# %%
print("\nInformações do DataFrame limpo:")
df_limpo.info() # verificando o resumo do dataframe limpo


# %%

from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()     

# CARREGANDO OS DADOS NO BANCO DE DADOS

db_password = os.getenv("DB_PASSWORD")

if not db_password:
    print("ERRO: A variável de ambiente DB_PASSWORD não está definida.")

else:
    try:
        connection_string = f'postgresql://postgres:{db_password}@localhost:5432/agrotorres_db'
        
        engine = create_engine(connection_string)   # cria a 'engine' ponto de conexão com o banco
        
        df_limpo.to_sql('safra', engine, if_exists='replace', index=False)
        print("Dados carregados com sucesso na tabela 'safra'!")

    except Exception as e:
        print(f"Ocorreu um erro ao carregar os dados: {e}")
