import pandas as pd
import polars as pl
from datetime import datetime

ENDERECO_DADOS = './../DADOS/'

try:
    inicio = datetime.now()
    print('Carregando dados...')

    # Dataframe para controle (principal)
    df_bolsa_familia = None

    lista_arquivos = ['202601_NovoBolsaFamilia.csv', '202602_NovoBolsaFamilia.csv', '202603_NovoBolsaFamilia.csv', '202604_NovoBolsaFamilia.csv', '202605_NovoBolsaFamilia.csv']

    for nome in lista_arquivos:
        print(f'Processando os arquivos {nome}')
        

    # Pandas - Tempo de execução: 0:00:38.827884
        df = pd.read_csv(ENDERECO_DADOS + nome, sep=';', encoding='iso-8859-1')
    # print(df_bolsa_familia)

    # Polars - Tempo de execução: 0:00:11.700289
        # df = pl.read_csv(ENDERECO_DADOS + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        
        else:
            df_bolsa_familia = pd.concat([df_bolsa_familia, df])

        del df

    print(df_bolsa_familia)

    final = datetime.now()
    print(f'Tempo de execução: {final - inicio}')

except Exception as e:
    print(f"Erro ao obter dados : {e}")