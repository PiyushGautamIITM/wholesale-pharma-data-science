# src/data_loader.py
import pandas as pd
import streamlit as st
from typing import Tuple

@st.cache_data(show_spinner=False)
def load_data(csv_path: str) -> pd.DataFrame:
    """Load dataset and basic parsing."""
    df = pd.read_csv(csv_path, parse_dates=["Date", "Expiry Date"])
    # ensure correct dtypes
    df["Quantity Sold"] = df["Quantity Sold"].astype(int)
    df["Total Invoice Value (₹)"] = df["Total Invoice Value (₹)"].astype(float)
    return df

def aggregate_monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    monthly = df.groupby("Month")["Total Invoice Value (₹)"].sum().reset_index()
    return monthly
