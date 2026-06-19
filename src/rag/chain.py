from langchain_core.runnables import RunnableLambda


def build_rag_chain_with_sources(retriever, llm):
    """답변과 함께 사용한 문서 정보 반환."""
    def format_response(inputs):
        return {
            "answer": inputs["answer"],
            "sources": [
                {
                    "url": doc.metadata.get("url"),
                    "title": doc.metadata.get("title"),
                    "snippet": doc.page_content[:200],
                }
                for doc in inputs["docs"]
            ],
        }

    chain = (
        {
            "docs": retriever,
            "question": RunnablePassthrough(),
        }
        | RunnableLambda(lambda x: {
            "docs": x["docs"],
            "question": x["question"],
            "context": format_docs(x["docs"]),
        })
        | RunnableLambda(lambda x: {
            "docs": x["docs"],
            "answer": (PROMPT | llm | StrOutputParser()).invoke({
                "context": x["context"],
                "question": x["question"],
            }),
        })
        | RunnableLambda(format_response)
    )
    return chain


result = chain.invoke(question)
print(result["answer"])
print("--- 출처 ---")
for src in result["sources"]:
    print(f"- {src['title']}: {src['url']}")
