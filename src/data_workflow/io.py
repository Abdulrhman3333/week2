import pandas as pd
from pathlib import Path

def read_orders_csv(path: Path):
    return pd.read_csv(path,dtype={"order_id": "string", "user_id": "string"},na_values=["", "null", "None", "NA", "N/A" ],keep_default_na=True)

def read_users_csv(path: Path):
    return pd.read_csv(path,dtype={"order_id": "string", "user_id": "string"},na_values=["", "null", "None", "NA", "N/A" ],keep_default_na=True)

def read_parquet(path: Path):
    return pd.read_parquet(path)

def write_parquet(df: pd.DataFrame, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
