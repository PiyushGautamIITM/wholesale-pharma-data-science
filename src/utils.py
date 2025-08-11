# src/utils.py
import pandas as pd
import joblib
from pathlib import Path

MODEL_PATH = Path("models/late_payment_model.pkl")

def load_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    else:
        return None

def export_filtered(df: pd.DataFrame, out_path="exports/filtered_export.xlsx"):
    df.to_excel(out_path, index=False)
    return out_path
