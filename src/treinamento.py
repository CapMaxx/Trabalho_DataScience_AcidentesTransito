import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

import joblib


# ==========================
# CARREGAR DADOS
# ==========================

df = pd.read_csv(
    "../dados/acidentes_tratados.csv",
    sep=None,
    engine="python",
    encoding="latin1"
)


print("Dados carregados!")

print(df.head())


# ==========================
# DISTRIBUIÇÃO
# ==========================

print("\nDistribuição:")

print(
    df["gravidade"].value_counts()
)



# ==========================
# COLUNAS USADAS
# ==========================


colunas = [

    "fase_dia",

    "condicao_metereologica",

    "tipo_pista",

    "tracado_via",

    "uso_solo",

    "veiculos",

    "uf",

    "br"

]


X = df[colunas].copy()


y = df["gravidade"]



# ==========================
# TRATAR TEXTOS
# ==========================

encoders = {}


for coluna in X.columns:


    encoder = LabelEncoder()


    X[coluna] = encoder.fit_transform(

        X[coluna].astype(str)

    )


    encoders[coluna] = encoder



# ==========================
# TRATAR RESULTADO
# ==========================


encoder_y = LabelEncoder()


y = encoder_y.fit_transform(y)



print("\nClasses:")

print(

    encoder_y.classes_

)



# ==========================
# SEPARAR TREINO E TESTE
# ==========================


X_treino, X_teste, y_treino, y_teste = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)



# ==========================
# MODELO
# ==========================


modelo = RandomForestClassifier(

    n_estimators=300,

    random_state=42,

    class_weight="balanced"

)



# ==========================
# TREINAR
# ==========================


modelo.fit(

    X_treino,

    y_treino

)



# ==========================
# TESTE
# ==========================


previsoes = modelo.predict(

    X_teste

)



print("\nAcurácia:")

print(

    accuracy_score(

        y_teste,

        previsoes

    )

)



print("\nMatriz de confusão:")

print(

    confusion_matrix(

        y_teste,

        previsoes

    )

)



print("\nRelatório:")

print(

    classification_report(

        y_teste,

        previsoes,

        target_names=encoder_y.classes_

    )

)



# ==========================
# PROBABILIDADES
# ==========================


probabilidades = modelo.predict_proba(

    X_teste

)



print("\nExemplos de probabilidade:")



for i in range(5):


    classe = probabilidades[i].argmax()


    print(

f"""

Entrada {i+1}


Grave:

{probabilidades[i][0]*100:.2f}%


Leve:

{probabilidades[i][1]*100:.2f}%


Resultado:

{encoder_y.classes_[classe]}

"""

    )



# ==========================
# SALVAR MODELO
# ==========================


joblib.dump(

    modelo,

    "../modelo/modelo_random_forest.pkl"

)


joblib.dump(

    encoders,

    "../modelo/encoders.pkl"

)


joblib.dump(

    encoder_y,

    "../modelo/encoder_y.pkl"

)



print("Modelo salvo!")