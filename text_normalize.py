import re

def clean_text(text):
    if not isinstance(text, str):
        return text

    # 1. NBSP·zero-width 같은 특수 공백 정리
    text = text.replace("\xa0", " ").replace("​", "")

    # 2. 여러 공백을 하나로
    text = re.sub(r"\s+", " ", text)

    # 3. 양 끝 trim
    text = text.strip()

    return text


df["text_clean"] = df["text"].apply(clean_text)
