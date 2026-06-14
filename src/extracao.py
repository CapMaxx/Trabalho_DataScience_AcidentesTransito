import pandas as pd

def extrair_csv():
    caminho = "../dados/acidentes.csv"
    df = pd.read_csv(
        caminho,
        sep=";"
    )

    return df

if __name__ == "__main__":
    dados = extrair_csv()
    print(dados.head())