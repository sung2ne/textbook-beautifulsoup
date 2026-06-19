import logging
from src.adapters.quotes import QuotesAdapter
from src.adapters.books import BooksAdapter
from src.dedup import dedup_pipeline
from src.storage import HeadlineStorage


logger = logging.getLogger(__name__)


def run_collection():
    storage = HeadlineStorage()
    adapters = [QuotesAdapter(), BooksAdapter()]

    all_headlines = []
    for adapter in adapters:
        all_headlines.extend(adapter.scrape())

    logger.info(f"수집: {len(all_headlines)}건")
    deduped = dedup_pipeline(all_headlines)
    logger.info(f"중복 제거 후: {len(deduped)}건")

    inserted = storage.upsert_many(deduped)
    logger.info(f"DB 적재: {inserted}건 (UPSERT)")
    logger.info(f"누적 행 수: {storage.count()}")

    return deduped


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )
    run_collection()
