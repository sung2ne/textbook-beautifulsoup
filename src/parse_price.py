import re
from decimal import Decimal


def parse_price(text: str) -> tuple[Decimal | None, str]:
    """가격 텍스트에서 (금액, 통화) 추출."""
    # 통화 기호 매핑
    currency_map = {
        "₩": "KRW",
        "$": "USD",
        "€": "EUR",
        "£": "GBP",
        "¥": "JPY",
    }

    currency = None
    for symbol, code in currency_map.items():
        if symbol in text:
            currency = code
            break

    # 숫자만 추출 (콤마·점 처리)
    match = re.search(r"[\d,]+(?:\.\d+)?", text)
    if not match:
        return None, currency or "UNKNOWN"

    number_str = match.group().replace(",", "")
    try:
        return Decimal(number_str), currency or "UNKNOWN"
    except Exception:
        return None, currency or "UNKNOWN"


# 테스트
print(parse_price("£51.77"))        # (Decimal('51.77'), 'GBP')
print(parse_price("29,900원"))      # (Decimal('29900'), 'UNKNOWN' — 원은 매핑 추가 필요)
print(parse_price("₩45,000"))       # (Decimal('45000'), 'KRW')
print(parse_price("$1,299.99"))     # (Decimal('1299.99'), 'USD')
