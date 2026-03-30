
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

st.set_page_config(page_title="Modern Data Platform Dashboard", layout="wide")

st.title("📊 Sales Analytics Dashboard")

engine = create_engine("sqlite:///warehouse.db")

df = pd.read_sql("SELECT * FROM fato_vendas", engine)

total = df["valor_total"].sum()

c1,c2 = st.columns(2)

c1.metric("Total Sales", f"$ {total:,.2f}")
c2.metric("Records", len(df))

st.subheader("Sales by Product")

chart = df.groupby("produto")["valor_total"].sum()

st.bar_chart(chart)
