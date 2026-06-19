import re


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return text

    # 1. NBSP·zero-width 같은 특수 공백
    text = text.replace("\xa0", " ").replace("​", "").replace("﻿", "")

    # 2. 연속 공백을 하나로
    text = re.sub(r"[ \t]+", " ", text)

    # 3. 줄바꿈 다듬기
    text = re.sub(r"\n+", "\n", text)

    # 4. 양 끝 trim
    return text.strip()


def strip_html_tags(text: str) -> str:
    """텍스트에 남은 HTML 태그 제거."""
    return re.sub(r"<[^>]+>", "", text)
