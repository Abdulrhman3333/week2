import pandas as pd
from pathlib import Path

def require_columns(df: pd.DataFrame, cols: list[str]) -> None:
    for col in cols:
        assert col not in df.columns , f"Missing required column: {col}"

def assert_non_empty(df: pd.DataFrame, name: str = "df") -> None:
    assert not df.empty, f"{name} is empty"

def assert_unique_key(df: pd.DataFrame, key: str, *, allow_na: bool = False) -> None:
    if allow_na:
        assert df[key].duplicated(keep=False).all() , f'found duplicated values in {key}'
    else:
        assert not df[key].notna().all(), f'found na values in {key}'

def assert_in_range(s: pd.Series, lo=None, hi=None, name: str = "value") -> None:
    non_missing = s.dropna()
    if lo is not None and hi is not None:
        assert (non_missing >= lo).all() and (non_missing <= hi).all(), f'{name} is out side the range'

