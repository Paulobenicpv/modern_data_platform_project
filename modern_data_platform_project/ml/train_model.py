import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

def train_model(df):

    df_group = df.groupby("data")["valor_total"].sum().reset_index()

    df_group["dia"] = df_group["data"].dt.day
    df_group["mes"] = df_group["data"].dt.month

    X = df_group[["dia","mes"]]
    y = df_group["valor_total"]

    model = RandomForestRegressor()

    model.fit(X,y)

    # cria pasta automaticamente
    os.makedirs("outputs", exist_ok=True)

    joblib.dump(model,"outputs/model.pkl")

    print("Modelo treinado com sucesso")