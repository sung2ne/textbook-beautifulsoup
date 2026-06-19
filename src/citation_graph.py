import networkx as nx
from src.semantic_scholar import get_paper, get_citations, get_references


def build_citation_graph(seed_paper_id: str, depth: int = 1, max_per_node: int = 20):
    G = nx.DiGraph()
    seen = set()
    queue = [(seed_paper_id, 0)]

    while queue:
        paper_id, current_depth = queue.pop(0)
        if paper_id in seen:
            continue
        seen.add(paper_id)

        try:
            paper = get_paper(paper_id, "title,year,citationCount")
        except Exception:
            continue

        G.add_node(paper_id, **paper)

        if current_depth < depth:
            for ref in get_references(paper_id, limit=max_per_node):
                if not ref.get("citedPaper"):
                    continue
                cited = ref["citedPaper"]
                cited_id = cited.get("paperId")
                if cited_id:
                    G.add_edge(paper_id, cited_id)
                    queue.append((cited_id, current_depth + 1))

    return G


G = build_citation_graph("10.1145/3534678.3539019", depth=1, max_per_node=20)
print(f"노드 수: {G.number_of_nodes()}")
print(f"엣지 수: {G.number_of_edges()}")
