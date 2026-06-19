import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque


def bfs_crawl(start_url: str, max_pages: int = 100, same_domain: bool = True):
    """BFS로 사이트 내 페이지 발견."""
    visited = set()
    queue = deque([start_url])
    start_domain = urlparse(start_url).netloc

    while queue and len(visited) < max_pages:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except Exception:
            continue

        yield url

        soup = BeautifulSoup(response.content, "lxml")
        for a in soup.find_all("a", href=True):
            href = urljoin(url, a["href"])
            if same_domain and urlparse(href).netloc != start_domain:
                continue
            if "#" in href:
                href = href.split("#")[0]
            if href not in visited:
                queue.append(href)


# 사용
for url in bfs_crawl("https://quotes.toscrape.com", max_pages=20):
    print(url)
