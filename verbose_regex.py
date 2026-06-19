import re

pattern = re.compile(r"""
    \b                  # 단어 경계
    (\d{4})             # 연도 (4자리)
    [-/]                # 구분자
    (\d{1,2})           # 월 (1~2자리)
    [-/]                # 구분자
    (\d{1,2})           # 일 (1~2자리)
    \b
""", re.VERBOSE)

matches = pattern.findall("출간일: 2026-03-15, 갱신: 2026/4/1")
print(matches)
# [('2026', '03', '15'), ('2026', '4', '1')]
