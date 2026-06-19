from src.rag.retriever import get_retriever
from src.rag.llm import llm
from src.rag.chain import build_rag_chain


retriever = get_retriever(k=5)
chain = build_rag_chain(retriever, llm)

# 질문
question = "BeautifulSoup으로 div 안의 텍스트를 어떻게 추출하나요?"
answer = chain.invoke(question)
print(answer)
