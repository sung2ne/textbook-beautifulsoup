import httpx

with httpx.Client() as client:
    response = client.get("https://quotes.toscrape.com")
    print(response.status_code)

    response = client.get("https://quotes.toscrape.com/page/2/")
    print(response.status_code)
