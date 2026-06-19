def discover_all_urls(base_url: str) -> list[str]:
    """가능한 모든 방법으로 URL 목록 수집."""
    # 1. sitemap 시도
    try:
        items = list(fetch_sitemap_urls(f"{base_url}/sitemap.xml"))
        if items:
            return [i["url"] for i in items]
    except Exception:
        pass

    # 2. 카테고리 페이지 시도
    try:
        urls = discover_books_urls(base_url)
        if urls:
            return urls
    except Exception:
        pass

    # 3. BFS 폴백
    return list(bfs_crawl(base_url, max_pages=100))
