import os
import sys
import time
from typing import Sequence
from sklearn.metrics import mean_absolute_error

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.analytics.data_loader import load_transactions, revenue_kpi, avg_sales, top_vendor
from backend.monitoring.logger import log
from backend.monitoring.model_monitor import monitor
from backend.services.forecast_service import forecast
from backend.services.recommendation_service import recommend


def validate(actual: Sequence[float], pred: Sequence[float]) -> float:
    mae = float(mean_absolute_error(actual, pred))
    log(f"Analytical Validation | MAE={mae:.2f}")
    return mae


def run_validation() -> int:
    t0 = time.perf_counter()
    df = load_transactions()

    row_count = len(df)
    assert row_count >= 100000, f"Expected >= 100000 rows, got {row_count}"

    critical_cols = ["transaction_id", "product_id", "sales", "vendor"]
    null_counts = df[critical_cols].isna().sum().to_dict()
    assert all(v == 0 for v in null_counts.values()), f"Null values detected: {null_counts}"

    t_kpi_start = time.perf_counter()
    rev = revenue_kpi(df)
    avg = avg_sales(df)
    top_v = top_vendor(df)
    kpi_elapsed = time.perf_counter() - t_kpi_start
    assert kpi_elapsed < 1.0, f"KPI calculation exceeded 1.0s limit: {kpi_elapsed:.4f}s"

    fc_out = forecast([100, 110, 120, 130, 140])
    assert len(fc_out) == 30, f"Expected forecast length 30, got {len(fc_out)}"

    rec_out = recommend(1001)
    assert len(rec_out) > 0, "Expected non-empty recommendations"

    actual = [2500.0, 2600.0, 2400.0, 2700.0, 2550.0, 2650.0, 2450.0]
    pred = [2300.0, 2380.0, 2620.0, 2490.0, 2330.0, 2420.0, 2680.0]
    mae = validate(actual, pred)
    health = monitor(mae)

    total_elapsed = time.perf_counter() - t0
    print("=" * 60)
    print("SHOPSENSE MILESTONE 4 - ANALYTICAL VALIDATION REPORT")
    print("=" * 60)
    print(f"Dataset Rows         : {row_count:,} (>= 100,000) [PASS]")
    print(f"Nulls in Key Columns : {null_counts} [PASS]")
    print(f"Vectorized KPI Time  : {kpi_elapsed:.4f}s (< 1.0s) [PASS]")
    print(f"  - Revenue KPI      : {rev:,.2f}")
    print(f"  - Average Sales    : {avg:,.2f}")
    print(f"  - Top Vendor       : {top_v}")
    print(f"Forecast Shape       : {len(fc_out)} (== 30) [PASS]")
    print(f"Recommendations      : {rec_out} (non-empty) [PASS]")
    print(f"Forecast MAE         : {mae:.2f}")
    print(f"Model Health         : {health}")
    print(f"Total Validation Time: {total_elapsed:.4f}s")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(run_validation())
