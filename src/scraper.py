from typing import Iterable


def scrape_many_dynamic(urls: list[str]) -> list[ProductSnapshot]:
    snapshots = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for url in urls:
            page = browser.new_page()
            try:
                page.goto(url, wait_until="networkidle", timeout=30000)
                page.wait_for_selector("p.price_color", timeout=10000)
                html = page.content()
                soup = BeautifulSoup(html, "lxml")
                snapshot = _parse_product(soup, url)
                if snapshot:
                    snapshots.append(snapshot)
            except Exception as e:
                logger.error(f"실패 {url}: {e}")
            finally:
                page.close()
        browser.close()
    return snapshots
