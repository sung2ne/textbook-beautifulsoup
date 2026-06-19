import logging

logger = logging.getLogger(__name__)


def extract_quotes(soup):
    quotes = soup.select("div.quote")
    if not quotes:
        logger.error("ALERT: div.quote 매칭 0개. selector가 깨졌을 수 있음.")
        # 디버깅용 HTML 일부 저장
        with open("debug_failed.html", "w", encoding="utf-8") as f:
            f.write(str(soup)[:5000])
    elif len(quotes) < 5:  # 평소 10개라면
        logger.warning(f"ALERT: quote 개수가 평소보다 적음 ({len(quotes)}개)")

    return quotes
