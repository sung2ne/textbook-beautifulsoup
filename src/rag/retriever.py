from langchain_chroma import Chroma
from langchain.embeddings.base import Embeddings
from sentence_transformers import SentenceTransformer


class SentenceTransformerEmbeddings(Embeddings):
    """LangChain Embeddings 인터페이스 어댑터."""
    def __init__(self, model_name: str = "jhgan/ko-sroberta-multitask"):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.model.encode(texts).tolist()

    def embed_query(self, text: str) -> list[float]:
        return self.model.encode(text).tolist()


def get_retriever(persist_dir: str = "./chroma_db", k: int = 5):
    embeddings = SentenceTransformerEmbeddings()
    vectorstore = Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings,
        collection_name="wiki",
    )
    return vectorstore.as_retriever(search_kwargs={"k": k})


# 사용
retriever = get_retriever()
docs = retriever.invoke("Python 웹 스크래핑")
for doc in docs:
    print(doc.page_content[:100])
    print(doc.metadata)
