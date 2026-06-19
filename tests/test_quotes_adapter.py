import pytest
from src.adapters.quotes import QuotesAdapter


@pytest.fixture
def sample_html():
    with open("tests/fixtures/quotes_sample.html", encoding="utf-8") as f:
        return f.read()


def test_extract_returns_records(sample_html):
    adapter = QuotesAdapter()
    records = list(adapter.extract_headlines(sample_html))
    assert len(records) == 10
    assert records[0]["title"]
    assert records[0]["url"].startswith("https://quotes.toscrape.com")
