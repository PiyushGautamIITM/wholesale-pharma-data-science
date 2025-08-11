# src/ml_model.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
import joblib
from pathlib import Path

MODEL_PATH = Path("models/late_payment_model.pkl")

def prepare_ml_data(df: pd.DataFrame):
    df = df.copy()
    # target: Is Overdue (created in features.py)
    df = df.dropna(subset=["Is Overdue"])
    # simple feature set
    X = df[["Quantity Sold", "Unit Price (₹)", "GST (%)", "Days To Expiry", "Is Near Expiry", "Credit Terms (Days)"]]
    y = df["Is Overdue"]
    return X, y

def train_and_save_model(df: pd.DataFrame, n_estimators=100):
    X, y = prepare_ml_data(df)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=n_estimators, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]
    print(classification_report(y_test, preds))
    try:
        print("ROC AUC:", roc_auc_score(y_test, probs))
    except:
        pass
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    return model
