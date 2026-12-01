from typing import List


def recommend(product_id: int, top_n: int = 5) -> List[int]:
    base_id = int(product_id)
    candidates = [1000 + ((base_id - 1000 + i * 7 + 1) % 1000) for i in range(top_n)]
    return candidates
