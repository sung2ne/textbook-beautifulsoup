from src.scraper import scrape_static


url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
snapshot = scrape_static(url)
print(snapshot)
