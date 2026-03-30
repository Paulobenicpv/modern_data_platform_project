import streamlit as st
import pandas as pd
import plotly.express as px
import os
from sqlalchemy import create_engine

# -----------------------------
# CONFIGURAÇÃO DA PÁGINA
# -----------------------------
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# LOCALIZAÇÃO DO BANCO
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "warehouse.db")

engine = create_engine(f"sqlite:///{db_path}")

# -----------------------------
# CARREGAR DADOS
# -----------------------------
try:
    df = pd.read_sql("SELECT * FROM fato_vendas", engine)
except:
    st.error("❌ A tabela 'fato_vendas' não existe. Execute primeiro: python main.py")
    st.stop()

if df.empty:
    st.warning("⚠️ Nenhum dado encontrado no banco.")
    st.stop()

df["data"] = pd.to_datetime(df["data"])

# -----------------------------
# SIDEBAR (FILTROS)
# -----------------------------
st.sidebar.title("📊 Filters")

products = st.sidebar.multiselect(
    "Product",
    options=df["produto"].unique(),
    default=df["produto"].unique()
)

date_range = st.sidebar.date_input(
    "Date Range",
    [df["data"].min(), df["data"].max()]
)

df = df[
    (df["produto"].isin(products)) &
    (df["data"] >= pd.to_datetime(date_range[0])) &
    (df["data"] <= pd.to_datetime(date_range[1]))
]

# -----------------------------
# TÍTULO
# -----------------------------
st.title("📊 Sales Analytics Dashboard")

# -----------------------------
# KPIs
# -----------------------------
total_sales = df["valor_total"].sum()
total_orders = len(df)
avg_sale = df["valor_total"].mean()

if not df.empty:
    best_product = df.groupby("produto")["valor_total"].sum().idxmax()
else:
    best_product = "N/A"

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"$ {total_sales:,.2f}")
col2.metric("📦 Orders", total_orders)
col3.metric("📊 Avg Sale", f"$ {avg_sale:,.2f}")
col4.metric("🏆 Best Product", best_product)

st.divider()

# -----------------------------
# VENDAS POR PRODUTO
# -----------------------------
sales_product = (
    df.groupby("produto")["valor_total"]
    .sum()
    .reset_index()
)

fig_product = px.bar(
    sales_product,
    x="produto",
    y="valor_total",
    color="produto",
    text_auto=True,
    title="Sales by Product"
)

fig_product.update_layout(template="plotly_dark")

# -----------------------------
# TENDÊNCIA DE VENDAS
# -----------------------------
sales_time = (
    df.groupby("data")["valor_total"]
    .sum()
    .reset_index()
)

fig_time = px.line(
    sales_time,
    x="data",
    y="valor_total",
    markers=True,
    title="Sales Trend"
)

fig_time.update_layout(template="plotly_dark")

# -----------------------------
# LAYOUT DOS GRÁFICOS
# -----------------------------
c1, c2 = st.columns(2)

with c1:
    st.plotly_chart(fig_product, use_container_width=True)

with c2:
    st.plotly_chart(fig_time, use_container_width=True)

# -----------------------------
# DISTRIBUIÇÃO DE PRODUTOS
# -----------------------------
st.subheader("🏆 Sales Distribution")

top_products = (
    df.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

fig_top = px.pie(
    top_products,
    values="valor_total",
    names="produto",
    title="Sales Distribution"
)

st.plotly_chart(fig_top, use_container_width=True)

# -----------------------------
# TABELA
# -----------------------------
st.subheader("📄 Data Table")

st.dataframe(df, use_container_width=True)