import os
import numpy as np
import pandas as pd


def generate_dataset(output_path: str = "data/transactions_100k.csv", n_rows: int = 100000) -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    rng = np.random.default_rng(seed=42)
    df = pd.DataFrame(
        {
            "transaction_id": np.arange(1, n_rows + 1, dtype=np.int64),
            "product_id": rng.integers(1000, 2000, size=n_rows, dtype=np.int64),
            "sales": rng.integers(100, 5000, size=n_rows, dtype=np.int64),
            "vendor": rng.integers(1, 500, size=n_rows, dtype=np.int64),
        }
    )
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df):,} rows at {output_path}")
    return output_path


if __name__ == "__main__":
    generate_dataset()
