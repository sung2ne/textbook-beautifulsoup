from urllib.robotparser import RobotFileParser
from urllib.parse import urlparse


def can_crawl(url: str, user_agent: str = "MyRAGBot") -> bool:
    parsed = urlparse(url)
    rp = RobotFileParser()
    rp.set_url(f"{parsed.scheme}://{parsed.netloc}/robots.txt")
    try:
        rp.read()
    except Exception:
        return True  # robots.txt 없으면 허용
    return rp.can_fetch(user_agent, url)


# 크롤링 전 검사
urls = [...]
allowed = [u for u in urls if can_crawl(u)]
print(f"허용: {len(allowed)}/{len(urls)}")
