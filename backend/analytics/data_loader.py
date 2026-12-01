import os
import pandas as pd


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "transactions_100k.csv",
)


def load_transactions(path: str = DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path, low_memory=False)


def revenue_kpi(df: pd.DataFrame) -> float:
    return float(df["sales"].sum())


def avg_sales(df: pd.DataFrame) -> float:
    return float(df["sales"].mean())


def top_vendor(df: pd.DataFrame) -> int:
    return int(df.groupby("vendor")["sales"].sum().idxmax())
