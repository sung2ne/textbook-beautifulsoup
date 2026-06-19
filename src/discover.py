import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def discover_books_urls(start_url: str = "https://books.toscrape.com") -> list[str]:
    """books.toscrape.com의 모든 책 URL을 페이지네이션으로 찾기."""
    urls = []
    page = 1

    while True:
        url = f"{start_url}/catalogue/page-{page}.html"
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.content, "lxml")
        articles = soup.select("article.product_pod h3 a")
        if not articles:
            break

        for a in articles:
            href = a.get("href")
            if href:
                full_url = urljoin(f"{start_url}/catalogue/", href)
                urls.append(full_url)

        page += 1
        if page > 50:  # 안전 한도
            break

    return urls


print(f"발견된 책 URL: {len(discover_books_urls())}개")
