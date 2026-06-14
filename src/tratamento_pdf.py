import pandas as pd
import re


ARQUIVO_ENTRADA = "../dados/pdf/relatorio_extraido.csv"

ARQUIVO_SAIDA = "../dados/pdf/relatorio_tratado.csv"



print("Carregando PDF extraído...")


df = pd.read_csv(
    ARQUIVO_ENTRADA,
    encoding="utf-8"
)



# Corrigir acentuação

df["Conteudo_Original"] = (

    df["Conteudo_Original"]

    .astype(str)

    .str.encode(
        "latin1",
        errors="ignore"
    )

    .str.decode(
        "utf-8",
        errors="ignore"
    )

)



# Remover linhas vazias

df = df.dropna()



# Remover textos pequenos

df = df[
    df["Conteudo_Original"].str.len() > 10
]



# Remover páginas iniciais de apresentação

df = df[
    df["Pagina"] > 5
]



# Remover linhas com palavras de capa/créditos

remover = [

    "Ministério",

    "Ministro",

    "Secretário",

    "Diretor",

    "Colaboradores"

]


padrao = "|".join(remover)



df = df[
    ~df["Conteudo_Original"]
    .str.contains(
        padrao,
        case=False,
        na=False
    )
]



# Remover caracteres estranhos

df["Conteudo_Original"] = (

    df["Conteudo_Original"]

    .apply(

        lambda x:
        re.sub(
            r"\s+",
            " ",
            x
        )

    )

)



# Remover duplicados

df = df.drop_duplicates()



df.to_csv(

    ARQUIVO_SAIDA,

    index=False,

    encoding="utf-8-sig"

)



print("Tratamento finalizado!")

print(df.head(20))


print(
    f"Arquivo salvo em: {ARQUIVO_SAIDA}"
)