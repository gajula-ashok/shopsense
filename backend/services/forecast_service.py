from typing import List, Sequence
import numpy as np


def forecast(data: Sequence[float], steps: int = 30) -> List[float]:
    if not data:
        return [0.0] * steps
    arr = np.asarray(data, dtype=float)
    base = float(np.mean(arr))
    trend = float((arr[-1] - arr[0]) / max(1, len(arr) - 1)) if len(arr) > 1 else 0.0
    return [round(max(0.0, base + trend * (i + 1) * 0.1), 2) for i in range(steps)]
