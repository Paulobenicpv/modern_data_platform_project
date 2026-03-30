
from etl.extract import extract_data
from etl.transform import transform_data
from warehouse.load_warehouse import load_warehouse
from ml.train_model import train_model

def run_pipeline():
    df = extract_data()
    df = transform_data(df)
    load_warehouse(df)
    train_model(df)

if __name__ == "__main__":
    run_pipeline()
