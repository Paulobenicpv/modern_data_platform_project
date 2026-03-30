
# Modern Data Platform with Python

Projeto completo de engenharia de dados e BI.

Arquitetura:

Data Source → ETL → Data Warehouse → Machine Learning → API → Dashboard

Componentes:

ETL com Python
Data Warehouse
Machine Learning
API de dados
Dashboard interativo
Automação de pipeline

Executar:

pip install -r requirements.txt

python main.py

Dashboard:

streamlit run dashboard/app.py

API:

uvicorn api.api:app --reload
