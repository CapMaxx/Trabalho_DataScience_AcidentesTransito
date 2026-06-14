import pandas as pd

def limpar_dados(df):
    # remover duplicados
    df = df.drop_duplicates()

    # remover linhas vazias
    df = df.dropna()

    # criar gravidade
    df["gravidade"] = df["mortos"].apply(
        lambda x:
        "Grave"
        if x > 0
        else
        "Leve"
    )

    return df

if __name__ == "__main__":
    df = pd.read_csv(
        "../dados/acidentes.csv",
        sep=";",
        encoding="latin1"
    )

    tratado = limpar_dados(df)

    tratado.to_csv(
        "../dados/acidentes_tratados.csv",
        index=False
    )

    print("Dados tratados!")