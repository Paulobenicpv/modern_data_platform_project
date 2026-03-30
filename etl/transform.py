
import pandas as pd

def transform_data(df):

    df = df.drop_duplicates()

    df["data"] = pd.to_datetime(df["data"])

    df["valor_total"] = df["quantidade"] * df["preco"]

    df.to_csv("data/processed/vendas_tratadas.csv", index=False)

    return df
