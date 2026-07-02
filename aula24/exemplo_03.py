import pandas as pd
import polars as pl
from datetime import datetime  # trabalhar com o tempo
import os

ENDERECO_DADOS = './../DADOS/'

# pd = 0:01:47.381650
# pl = 0:00:32.057238

try:
    inicio = datetime.now()
    print('Carregando dados...')

    df_bolsa_familia = None
    lista_arquivos = []

    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)
    # print(lista_dir_arquivos)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)
    # print(lista_arquivos)
            
    for nome in lista_arquivos:
        print(f'Processando arquivo {nome}')
        # df = pd.read_csv(ENDERECO_DADOS + nome, sep=';', encoding='iso-8859-1')
        df = pl.read_csv(ENDERECO_DADOS + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df

        else:
            # pd.concat([df_bolsa_familia, df])
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])


        del df

        print(f'Aquivo {nome} processado com sucesso!')
        print(df_bolsa_familia.shape)
        
    final = datetime.now()
    print(f'Tempo de execução: {final - inicio}')

except Exception as e:
    print(f"Erro ao obter dados : {e}")