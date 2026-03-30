
from fastapi import FastAPI
import pandas as pd
from sqlalchemy import create_engine

app = FastAPI()

engine = create_engine("sqlite:///warehouse.db")

@app.get("/sales")

def get_sales():
    df = pd.read_sql("SELECT * FROM fato_vendas", engine)
    return df.to_dict()
