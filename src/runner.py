import logging
from src.storage import PriceStorage
from src.scraper import scrape_smart
from src.change_detection import detect_changes
from src.alerts import send_alert  # 다음 챕터


logger = logging.getLogger(__name__)


def run_monitoring():
    storage = PriceStorage()
    targets = storage.list_targets(enabled_only=True)

    logger.info(f"{len(targets)}개 상품 추적")

    for target in targets:
        url = target["url"]
        nickname = target["nickname"]
        target_price = target["target_price"]

        # 이전 스냅샷 (가장 최근 것)
        prev = storage.latest_snapshot(url)

        # 새 스냅샷
        snapshot = scrape_smart(url)
        if not snapshot:
            logger.error(f"스크래핑 실패: {nickname}")
            continue

        # 저장
        storage.save_snapshot(snapshot)
        curr = {
            "price": float(snapshot.price),
            "in_stock": snapshot.in_stock,
        }

        # 변화 감지
        changes = detect_changes(prev, curr, target_price)
        if changes:
            logger.info(f"[{nickname}] {changes}")
            for alert_msg in changes:
                send_alert(nickname, url, alert_msg, snapshot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run_monitoring()
