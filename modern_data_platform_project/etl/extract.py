
import pandas as pd

def extract_data():
    df = pd.read_csv("data/raw/vendas.csv")
    return df
