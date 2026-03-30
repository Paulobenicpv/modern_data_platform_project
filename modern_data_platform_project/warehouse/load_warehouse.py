import sqlite3
import os

def load_warehouse(df):

    # cria banco se não existir
    db_path = "warehouse.db"

    conn = sqlite3.connect(db_path)

    # grava tabela
    df.to_sql("fato_vendas", conn, if_exists="replace", index=False)

    conn.close()

    print("Data Warehouse criado com sucesso.")