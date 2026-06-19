import re

raw = """
        총 가격: 29,900원
        (배송비 포함)
"""

# 전체 trim
cleaned = raw.strip()

# 여러 공백을 하나로
cleaned = re.sub(r"\s+", " ", cleaned)

# 숫자만
price = int(re.sub(r"[^\d]", "", "29,900원"))

print(cleaned)  # '총 가격: 29,900원 (배송비 포함)'
print(price)    # 29900
