def test_similar_texts_close():
    embedder = Embedder()
    e1 = embedder.embed_text("Python으로 웹 스크래핑하기")
    e2 = embedder.embed_text("파이썬을 사용한 웹 크롤링")
    e3 = embedder.embed_text("오늘 점심 뭐 먹지")

    import numpy as np
    def cos(a, b):
        a, b = np.array(a), np.array(b)
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    sim_similar = cos(e1, e2)
    sim_different = cos(e1, e3)

    assert sim_similar > sim_different
    print(f"비슷한 의미: {sim_similar:.3f}")
    print(f"다른 의미:   {sim_different:.3f}")
