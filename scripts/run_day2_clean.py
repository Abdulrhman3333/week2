# Create a script that:
# 1. Loads raw CSVs
# 2. Runs quality checks (columns, non-empty)
# 3. Enforces schema
# 4. Creates missingness report → saves to `reports/missingness_orders.csv`
# 5. Normalizes status field → creates `status_clean`
# 6. Adds missing flags for `amount` and `quantity`
# 7. Validates ranges (amount >= 0, quantity >= 0)
# 8. Writes `orders_clean.parquet`



from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


from data_workflow.io import *
from data_workflow.config import *
from data_workflow.quality import *
from data_workflow.transforms import *



def main():
    paths = make_paths(ROOT)
    # 1. Loads raw CSVs
    orders = read_orders_csv(paths.raw / "orders.csv")

    # 2. Runs quality checks (columns, non-empty)
    require_columns(orders,['order_id','user_id','amount'])

    #3 enforce 
    orders = enforce_schema(orders)

    #4 Creates missingness
    missing_orders_report = missingness_report(orders)
    missing_orders_report.to_csv(ROOT / 'reports' / 'missingness_orders.csv')
    

    # 5. Normalizes
    orders['status_clean'] = normalize_text(orders['status'])

    # 6. Adds missing flags
    orders = add_missing_flags(orders,['amount','quantity'])

    # 7. Validates ranges
    assert_in_range(orders['amount'],0,9999,'amount')
    assert_in_range(orders['quantity'],0,9999,'quantity')

    # 8. Writes `orders_clean.parquet`
    write_parquet(orders,paths.processed / 'orders_clean.parquet')





if __name__ == "__main__":
    main()
