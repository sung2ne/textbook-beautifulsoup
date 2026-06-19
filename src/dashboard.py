def main():
    st.title("뉴스 헤드라인 대시보드")
    df = load_headlines()

    # 사이드바
    with st.sidebar:
        st.header("필터")

        # 소스 선택
        sources = st.multiselect(
            "소스",
            options=df["source"].unique(),
            default=df["source"].unique(),
        )

        # 기간
        date_range = st.date_input(
            "수집 기간",
            value=(df["scraped_at"].min().date(), df["scraped_at"].max().date()),
        )

        # 카테고리
        if "category" in df.columns:
            categories = st.multiselect(
                "카테고리",
                options=df["category"].dropna().unique(),
            )

    # 필터 적용
    filtered = df[df["source"].isin(sources)]
    if len(date_range) == 2:
        start, end = date_range
        filtered = filtered[
            (filtered["scraped_at"].dt.date >= start)
            & (filtered["scraped_at"].dt.date <= end)
        ]
    if categories:
        filtered = filtered[filtered["category"].isin(categories)]

    st.write(f"### 필터링된 헤드라인: {len(filtered)}건")
    st.dataframe(filtered)
