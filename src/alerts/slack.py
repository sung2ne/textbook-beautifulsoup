import os
import requests
import logging


logger = logging.getLogger(__name__)


def send_slack(message: str, blocks: list = None, webhook_url: str = None):
    webhook_url = webhook_url or os.environ.get("SLACK_WEBHOOK")
    if not webhook_url:
        logger.warning("SLACK_WEBHOOK not configured")
        return False

    payload = {"text": message}
    if blocks:
        payload["blocks"] = blocks

    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        response.raise_for_status()
        return True
    except requests.RequestException as e:
        logger.error(f"Slack 알림 실패: {e}")
        return False


def alert_slack_price(nickname, url, snapshot, message):
    blocks = [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": f"{nickname}"},
        },
        {
            "type": "section",
            "text": {"type": "mrkdwn", "text": f"*{message}*\n현재가: `{snapshot.price} {snapshot.currency}`"},
            "accessory": {
                "type": "image",
                "image_url": str(snapshot.image_url),
                "alt_text": nickname,
            } if snapshot.image_url else None,
        },
        {
            "type": "actions",
            "elements": [{
                "type": "button",
                "text": {"type": "plain_text", "text": "상품 보기"},
                "url": str(url),
            }],
        },
    ]
    return send_slack(message=message, blocks=blocks)
