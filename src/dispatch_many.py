from src.tasks import scrape_page


urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]

results = [scrape_page.delay(url) for url in urls]

# 결과 수집
for r in results:
    try:
        data = r.get(timeout=30)
        print(f"OK: {data['url']} ({data['count']}개)")
    except Exception as e:
        print(f"FAIL: {e}")
