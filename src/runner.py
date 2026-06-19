import logging
from src.adapters.quotes import QuotesAdapter
from src.adapters.books import BooksAdapter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)


def run_all_adapters():
    adapters = [QuotesAdapter(), BooksAdapter()]
    all_headlines = []
    for adapter in adapters:
        headlines = adapter.scrape()
        all_headlines.extend(headlines)

    print(f"총 {len(all_headlines)}건 수집")
    for h in all_headlines[:5]:
        print(f"  [{h.source}] {h.title[:50]}")
    return all_headlines


if __name__ == "__main__":
    run_all_adapters()
