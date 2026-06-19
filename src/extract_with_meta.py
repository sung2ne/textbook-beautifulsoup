import requests
from bs4 import BeautifulSoup
from src.html_to_md import html_to_markdown


def extract_page(url: str) -> dict:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "lxml")

    # 메타데이터
    title = (
        soup.select_one("h1")
        or soup.select_one("title")
        or soup.select_one("[property='og:title']")
    )
    title_text = (
        title["content"] if title and title.get("content") else title.get_text(strip=True)
        if title else "Untitled"
    )

    published = soup.select_one("[property='article:published_time']")
    published_text = published.get("content") if published else None

    author = soup.select_one("[name='author']") or soup.select_one(".author")
    author_text = (
        author.get("content") if author and author.get("content")
        else author.get_text(strip=True) if author else None
    )

    return {
        "url": url,
        "title": title_text,
        "author": author_text,
        "published_at": published_text,
        "markdown": html_to_markdown(response.text),
        "html_length": len(response.text),
        "markdown_length": len(html_to_markdown(response.text)),
    }
