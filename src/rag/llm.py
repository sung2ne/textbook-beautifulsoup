import os
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini",  # 또는 gpt-4o
    temperature=0,
    api_key=os.environ["OPENAI_API_KEY"],
)


# 단순 호출
response = llm.invoke("안녕")
print(response.content)
