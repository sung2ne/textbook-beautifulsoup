import httpx

response = httpx.get("https://quotes.toscrape.com")
print(response.status_code)
print(response.text[:100])
