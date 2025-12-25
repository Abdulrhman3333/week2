from pathlib import Path
import logging
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone

from data_workflow.io import *
from data_workflow.config import *
from data_workflow.quality import *
from data_workflow.transforms import *
from data_workflow.joins import *
from data_workflow.viz import *



log = logging.getLogger(__name__)



@dataclass(frozen=True)
class ETLConfig:
    root: Path
    processed_table: Path
    processed_orders_clean: Path
    processed_orders: Path
    raw_orders_csv:Path
    raw_users_csv:Path
    result_users:Path
    result_analytics:Path
    run_meta:Path

# Extract
def load_inputs(cfg):
    users = read_users_csv(cfg.raw_users_csv)
    orders = read_orders_csv(cfg.raw_orders_csv)
    return orders, users

#Transform
def transform(orders, users ):
    require_columns(users,  ["user_id", "country", "signup_date"])
    require_columns(orders, ["order_id", "user_id", "amount", "quantity", "created_at", "status"])
    assert_unique_key(users, "user_id")
    assert_non_empty(users, "users")
    orders = enforce_schema(orders)
    orders['status'] = normalize_text(orders['status'])
    orders = parse_datetime(orders, "created_at") 
    orders = add_time_parts(orders, "created_at")  
    joined = safe_left_join(orders, users,'user_id', validate="many_to_one", suffixes=('_order','_user'))
    assert len(joined) == len(orders), "number of rows don't match"
    joined = joined.assign(amount_winsorized = winsorize(joined['amount']))
    return joined


#Load
def load_outputs(analytics, users, cfg):
    write_parquet(users, cfg.result_users)
    write_parquet(analytics, cfg.result_analytics)

def write_run_meta(cfg, analytics):
    
    meta = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "rows_out": int(len(analytics)),
        "config": {k: str(v) for k, v in asdict(cfg).items()},
    }
    
    cfg.run_meta.parent.mkdir(parents=True, exist_ok=True)
    cfg.run_meta.write_text(json.dumps(meta, indent=2))







def run_etl(cfg):
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    
    log.info("Loading inputs")
    orders, users = load_inputs(cfg)
    
    log.info("Transforming ( users=%s, orders=%s,)", len(users), len(orders))
    analytics = transform(orders, users)
    
    log.info("Writing outputs to %s", cfg.result_analytics.parent)
    load_outputs(analytics, users, cfg)
    
    log.info("Writing run metadata: %s", cfg.run_meta)
    write_run_meta(cfg, analytics=analytics)
    
    log.info("ETL complete: %s rows in analytics table", len(analytics))

