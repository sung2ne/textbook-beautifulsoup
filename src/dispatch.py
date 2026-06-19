from src.tasks import scrape_page


# 비동기 호출 (즉시 반환)
result = scrape_page.delay("https://quotes.toscrape.com")
print(f"Task ID: {result.id}")

# 결과 대기 (선택)
data = result.get(timeout=30)
print(data)
