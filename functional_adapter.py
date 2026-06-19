def scrape_quotes() -> list[Headline]:
    html = fetch_html("https://quotes.toscrape.com")
    soup = BeautifulSoup(html, "lxml")
    headlines = []
    for quote in soup.select("div.quote"):
        try:
            h = Headline(
                source="quotes-news",
                title=quote.select_one("span.text").get_text(strip=True)[:200],
                url=f"https://quotes.toscrape.com/author/{...}",
            )
            headlines.append(h)
        except Exception:
            pass
    return headlines
