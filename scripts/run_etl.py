from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from data_workflow.etl import ETLConfig, run_etl

ROOT = Path(__file__).resolve().parents[1]

cfg = ETLConfig(
    root= ROOT,
    processed_table= ROOT / 'data' / 'processed' / 'analytics_table.parquet',
    processed_orders_clean= ROOT / 'data' / 'processed' / 'orders_clean.parquet',
    processed_orders= ROOT / 'data' / 'processed' / 'orders.parquet',
    raw_orders_csv=ROOT / 'data' / 'raw' / 'orders.csv',
    raw_users_csv=ROOT / 'data' / 'raw' / 'users.csv',
    result_users=ROOT / "data" / "processed" / 'users.parquet',
    result_analytics=ROOT / "data" / "processed" / 'analytics_table.parquet',
    run_meta=ROOT / "data" / "processed" / '_run_meta.json',
)


if __name__ == '__main__':
    run_etl(cfg)

