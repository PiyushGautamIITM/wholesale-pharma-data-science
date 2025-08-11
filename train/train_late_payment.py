# train/train_late_payment.py
import pandas as pd
from src.data_loader import load_data
from src.features import add_derived_features
from src.ml_model import train_and_save_model

CSV_PATH = "data/wholesale_pharma_india_5000.csv"

def main():
    df = load_data(CSV_PATH)
    df = add_derived_features(df)
    model = train_and_save_model(df)
    print("Model trained and saved.")

if __name__ == "__main__":
    main()
