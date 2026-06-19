import streamlit as st
from src.rag.retriever import get_retriever
from src.rag.llm import llm
from src.rag.chain import build_rag_chain_with_sources


st.title("RAG 챗봇")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 기존 메시지 표시
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("sources"):
            with st.expander("출처"):
                for s in msg["sources"]:
                    st.write(f"- [{s['title']}]({s['url']})")

# 사용자 입력
if prompt := st.chat_input("질문을 입력하세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("생각 중..."):
            retriever = get_retriever(k=5)
            chain = build_rag_chain_with_sources(retriever, llm)
            result = chain.invoke(prompt)

        st.write(result["answer"])
        with st.expander("출처"):
            for s in result["sources"]:
                st.write(f"- [{s['title']}]({s['url']})")

        st.session_state.messages.append({
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"],
        })
