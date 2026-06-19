from datetime import datetime
from decimal import Decimal


def detect_changes(prev: dict | None, curr: dict, target_price: Decimal | None = None) -> list[str]:
    """현재 스냅샷과 이전 스냅샷·목표가를 비교해 알림 사유 리스트 반환."""
    alerts = []

    # 1. 최초 수집
    if prev is None:
        if target_price and curr["price"] <= float(target_price):
            alerts.append(f"최초 수집부터 목표가 이하: {curr['price']}")
        return alerts

    prev_price = prev["price"]
    curr_price = curr["price"]

    # 2. 재고 변화
    if prev["in_stock"] and not curr["in_stock"]:
        alerts.append("재고 소진")
    elif not prev["in_stock"] and curr["in_stock"]:
        alerts.append("재고 충전됨")

    # 3. 가격 하락
    if curr_price < prev_price:
        change_pct = ((curr_price - prev_price) / prev_price) * 100
        alerts.append(f"가격 하락: {prev_price} → {curr_price} ({change_pct:.1f}%)")

    # 4. 가격 상승 (참고용)
    elif curr_price > prev_price:
        change_pct = ((curr_price - prev_price) / prev_price) * 100
        if change_pct > 10:  # 10% 이상 상승만 알림
            alerts.append(f"가격 급등: {prev_price} → {curr_price} ({change_pct:.1f}%)")

    # 5. 목표가 도달
    if target_price:
        prev_above = prev_price > float(target_price)
        curr_below = curr_price <= float(target_price)
        if prev_above and curr_below:
            alerts.append(f"🎯 목표가 도달! {curr_price} <= {target_price}")

    return alerts
