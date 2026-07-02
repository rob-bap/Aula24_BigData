import pandas as pd
import polars as pl
from datetime import datetime  # trabalhar com o tempo

ENDERECO_DADOS = './../DADOS/'

try:
    inicio = datetime.now()
    print('Carregando dados...')

    # Pandas - Tempo de execução: 0:00:17.976563
    # df_bolsa_familia = pd.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', sep=';', encoding='iso-8859-1')
    # print(df_bolsa_familia)

    # Polars - Tempo de execução: 0:00:05.684546
    df_bolsa_familia = pl.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', separator=';', encoding='iso-8859-1')
    print(df_bolsa_familia)

    final = datetime.now()
    print(f'Tempo de execução: {final - inicio}')

except Exception as e:
    print(f"Erro ao obter dados : {e}")