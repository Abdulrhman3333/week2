import logging
import sys
from pathlib import Path

# Ensure local src/ is importable before importing project modules
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from data_workflow.config import make_paths
from data_workflow.io import read_orders_csv, write_parquet
from data_workflow.transforms import enforce_schema

logger = logging.getLogger(__name__)
paths = make_paths(ROOT)


def main() -> None:
    df = read_orders_csv(paths.raw / "orders.csv")
    df = enforce_schema(df)
    write_parquet(df, paths.processed / "orders.parquet")

    logger.info('row count: %d', len(df))
    logger.info('paths: %s', paths)


if __name__ == "__main__":
    main()