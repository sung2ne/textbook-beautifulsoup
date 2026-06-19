class QuotesAdapter(NewsAdapter):
    SOURCE_NAME = "quotes-news"
    BASE_URL = "https://quotes.toscrape.com"

    def extract_headlines(self, html):
        soup = BeautifulSoup(html, "lxml")
        for quote in soup.select("div.quote"):
            text = quote.select_one("span.text").get_text(strip=True)
            author = quote.select_one("small.author").get_text(strip=True)
            # 명언을 "헤드라인"으로 가장
            yield {
                "title": text[:200],
                "url": f"{self.BASE_URL}/author/{author.replace(' ', '-')}",
                "category": "wisdom",
                "summary": f"by {author}",
            }
