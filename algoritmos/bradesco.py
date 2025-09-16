import pandas as pd

def ler_csv(caminho_arquivo):
    try:
        df = pd.read_csv(caminho_arquivo, sep=';', header=None, skiprows=2, encoding='latin-1')

        return df
        
    except FileNotFoundError:
        print(f"Error: O arquivo '{caminho_arquivo}'. não foi encontrado")
        return None
    except Exception as e:
        print(f"Ocorreu um erro durante a leitura do arquivo CSV: {e}")
        return None

def limpar_csv(df):
        
    df_pares = df.iloc[::2].reset_index(drop=True)
    df_impares = df.iloc[1::2].reset_index(drop=True)

        # Garante que os dois têm o mesmo tamanho (caso o arquivo tenha número ímpar de linhas)
    min_len = min(len(df_pares), len(df_impares))
    df_pares = df_pares.iloc[:min_len]
    df_impares = df_impares.iloc[:min_len]

        # Junta coluna a coluna, concatenando os textos com um espaço
    df = df_pares.astype(str) + " " + df_impares.astype(str)
    if len(df.columns) > 6:
        df = df.drop(columns=[df.columns[4], df.columns[5], df.columns[6]])
        df = df.replace('nan', ' ', regex=True)
        return df