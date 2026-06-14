import pandas as pd
import mysql.connector

df = pd.read_csv(
    "../dados/acidentes_tratados.csv"
)

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ch784585",
    database="acidentes"
)

cursor = conexao.cursor()

for _,linha in df.iterrows():

    sql = """
    INSERT INTO acidentes
    (
    uf,
    condicao_metereologica,
    tipo_pista,
    gravidade
    )
    VALUES
    (%s,%s,%s,%s)
    """
    valores = (
        linha["uf"],
        linha["condicao_metereologica"],
        linha["tipo_pista"],
        linha["gravidade"]
    )

    cursor.execute(
        sql,
        valores
    )

conexao.commit()

print("Banco atualizado!")

df.to_excel(
"../relatorios/acidentes.xlsx",
index=False
)