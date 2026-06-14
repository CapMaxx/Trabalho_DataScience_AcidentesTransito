from flask import Flask, render_template, request
import joblib
import pandas as pd
import os
import json


app = Flask(__name__)


# ======================================
# Caminhos dos arquivos
# ======================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


CAMINHO_MODELO = os.path.join(
    BASE_DIR,
    "modelo",
    "modelo_random_forest.pkl"
)


CAMINHO_ENCODERS = os.path.join(
    BASE_DIR,
    "modelo",
    "encoders.pkl"
)



# ======================================
# Carregar modelo e encoders
# ======================================

modelo = joblib.load(CAMINHO_MODELO)

encoders = joblib.load(CAMINHO_ENCODERS)

brs_disponiveis = sorted(
    encoders["br"].classes_,
    key=lambda x: int(x)
)

# ======================================
# Criar relação UF -> BR
# ======================================

df_dados = pd.read_csv(
    "../dados/acidentes_tratados.csv",
    sep=None,
    engine="python",
    encoding="latin1"
)


brs_por_estado = (
    df_dados
    .groupby("uf")["br"]
    .unique()
    .apply(list)
    .to_dict()
)


# ordenar BRs

for uf in brs_por_estado:

    brs_por_estado[uf] = sorted(
        [
            str(br)
            for br in brs_por_estado[uf]
        ]
    )

# ======================================
# Página inicial
# ======================================

@app.route("/")
def index():

    return render_template(

        "index.html",

        brs_por_estado=brs_por_estado

    )



# ======================================
# Fazer previsão
# ======================================

@app.route("/prever", methods=["POST"])
def prever():

    try:


        dados = {

            "fase_dia":
            request.form["fase_dia"],


            "condicao_metereologica":
            request.form["condicao_metereologica"],


            "tipo_pista":
            request.form["tipo_pista"],


            "tracado_via":
            request.form["tracado_via"],


            "uso_solo":
            request.form["uso_solo"],


            "veiculos":
            int(request.form["veiculos"]),


            "uf":
            request.form["uf"],


            "br":
            int(request.form["br"])

        }



        df = pd.DataFrame(
            [dados]
        )



        # ======================================
        # Aplicar LabelEncoder
        # ======================================

        colunas_encoder = [

            "fase_dia",
            "condicao_metereologica",
            "tipo_pista",
            "tracado_via",
            "uso_solo",
            "uf",
            "br"
        ]



        for coluna in colunas_encoder:


            encoder = encoders[coluna]


            valor = df[coluna].iloc[0]


            if valor in encoder.classes_:


                df[coluna] = encoder.transform(
                    df[coluna]
                )


            else:


                print(
                    f"Categoria não encontrada: {coluna} -> {valor}"
                )


                df[coluna] = -1



        # garantir mesma ordem do treinamento

        df = df[
            modelo.feature_names_in_
        ]



        # ======================================
        # Previsão
        # ======================================

        resultado_codigo = modelo.predict(
            df
        )[0]



        probabilidades_modelo = modelo.predict_proba(
            df
        )[0]



        probabilidades = {


            str(modelo.classes_[i]):

            round(
                probabilidades_modelo[i] * 100,
                2
            )


            for i in range(
                len(modelo.classes_)
            )

        }



        # ======================================
        # Converter resultado para texto
        # ======================================


        if resultado_codigo == 1:

            resultado = "Risco Grave"


        else:

            resultado = "Risco Leve"



        return render_template(

            "resultado.html",

            resultado=resultado,

            probabilidades=probabilidades

        )



    except Exception as erro:


        return f"""

        <h2>Erro:</h2>

        <pre>{erro}</pre>

        """




# ======================================
# Executar servidor
# ======================================

if __name__ == "__main__":

    app.run(
        debug=True
    )