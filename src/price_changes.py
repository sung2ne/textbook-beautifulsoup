from src.models import ProductSnapshot


def has_significant_change(
    old: ProductSnapshot,
    new: ProductSnapshot,
    threshold_pct: float = 1.0,
) -> bool:
    """가격 변화율이 임계값 이상인가."""
    if old.price == 0:
        return new.price != 0

    change_pct = abs((new.price - old.price) / old.price) * 100
    return change_pct >= threshold_pct
