from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from data_workflow.io import *
from data_workflow.config import *
from data_workflow.quality import *
from data_workflow.transforms import *
from data_workflow.joins import *

paths = make_paths(ROOT)


def main():
    #1 loads orders users
    orders = read_parquet(paths.processed / 'orders_clean.parquet')
    users = read_users_csv(paths.raw / 'users.csv')

    #2 Validates inputs (columns, uniqueness)
    require_columns(users,  ["user_id", "country", "signup_date"])
    require_columns(orders, ["order_id", "user_id", "amount", "quantity", "created_at", "status"])
    assert_unique_key(users, "user_id")

    #3 parses created_at
    orders = parse_datetime(orders, "created_at") 
    orders = add_time_parts(orders, "created_at")  

    #4 joins orders -> users
    joined = safe_left_join(orders, users,'user_id', validate="many_to_one", suffixes=('_order','_user'))
    assert len(joined) == len(orders), "number of rows don't match"

    #5 Winsorizes amount and adds outlier flag
    joined = joined.assign(amount_winsorized = winsorize(joined['amount']))

    #6 Writes analytics_table.parquet
    write_parquet(joined, paths.processed / 'analytics_table.parquet')

if __name__ == "__main__":
    main()