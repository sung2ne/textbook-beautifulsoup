import streamlit as st
import pandas as pd
import plotly.express as px


st.title("스크래핑 메트릭 대시보드")

df = pd.read_parquet("metrics.parquet")
df["started_at"] = pd.to_datetime(df["started_at"])

# 최근 30일
recent = df[df["started_at"] >= pd.Timestamp.now() - pd.Timedelta(days=30)]

st.metric("최근 1회 행 수", recent.iloc[-1]["rows_extracted"])
st.metric("평균 성공률", f"{recent['success_rate'].mean():.1%}")

# 시계열 차트
fig = px.line(recent, x="started_at", y="rows_extracted", title="수집 행 수 추이")
st.plotly_chart(fig)
