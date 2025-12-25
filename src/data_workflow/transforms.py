import pandas as pd
from pathlib import Path

def enforce_schema(df: pd.DataFrame) -> pd.DataFrame:
    df['order_id'] = df['order_id'].astype(str)
    df['user_id'] = df['user_id'].astype(str)
    df['amount'] = pd.to_numeric(df['amount'], errors="coerce")
    df['quantity'] = pd.to_numeric(df['quantity'], errors="coerce")
    return df

def missingness_report(df: pd.DataFrame) -> pd.DataFrame:
    report = pd.DataFrame({ 
        'n_missing': df.isnull().sum(),
        'p_missing': (df.isnull().sum() / len(df)) * 100
    }).sort_values('p_missing', ascending=False)
    return report

def add_missing_flags(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    for col in cols:
        df[f'{col}__isna'] = df[col].isna()
    return df

def normalize_text(s: pd.Series) -> pd.Series:
    return s.str.strip().str.casefold()

def apply_mapping(s: pd.Series, mapping: dict[str, str]) -> pd.Series:
    return s.map(mapping,na_action='ignore')

def dedupe_keep_latest(df: pd.DataFrame, key_cols: list[str], ts_col: str) -> pd.DataFrame:
    return df.sort_values(ts_col).drop_duplicates(subset=key_cols, keep='last').reset_index(drop=True)