import pandas as pd
import re


def clean_dataset(df):
    # 1. 텍스트 정제
    for col in ["text", "author", "title"]:
        if col in df:
            df[col] = df[col].apply(clean_text)

    # 2. 결측 처리
    df = df.dropna(subset=["text"])  # 본문 없으면 가치 없음
    df["tags"] = df["tags"].fillna("[]")  # 태그는 빈 리스트로

    # 3. 중복 제거
    df["content_hash"] = df["text"].apply(content_hash)
    df = df.drop_duplicates(subset=["content_hash"])

    # 4. 도메인 규칙
    df = df[df["text"].str.len() >= 10]

    # 5. 인덱스 정리
    df = df.reset_index(drop=True)

    return df
