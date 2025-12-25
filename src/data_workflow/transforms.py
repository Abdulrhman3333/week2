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

def parse_datetime(df: pd.DataFrame, col: str, *, utc: bool = True) -> pd.DataFrame:
    str_time = pd.to_datetime(df[col], errors="coerce", utc=utc)
    return df.assign(**{col: str_time})

def add_time_parts(df: pd.DataFrame, ts_col: str) -> pd.DataFrame:
    df[ts_col] = pd.to_datetime(df[ts_col])
    df['date'] = df[ts_col].dt.date
    df['year'] = df[ts_col].dt.year
    df['month'] = df[ts_col].dt.month
    df['dow'] = df[ts_col].dt.dayofweek
    df['hour'] = df[ts_col].dt.hour
    return df

def iqr_bounds(s: pd.Series, k: float = 1.5) -> tuple[float, float]:
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    IQR = q3 - q1

    lower_bound = q1 -  k * IQR
    upper_bound = q3 +  k * IQR

    return (lower_bound,upper_bound)

def winsorize(s: pd.Series, lo: float = 0.01, hi: float = 0.99) -> pd.Series:
    return s.clip(s.quantile(lo), s.quantile(hi))