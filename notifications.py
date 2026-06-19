import os
import requests


def send_slack(message, webhook=None):
    webhook = webhook or os.environ.get("SLACK_WEBHOOK")
    if not webhook:
        print("[알림 비활성화]", message)
        return
    requests.post(webhook, json={"text": message}, timeout=10)


def send_discord(message, webhook=None):
    webhook = webhook or os.environ.get("DISCORD_WEBHOOK")
    if not webhook:
        return
    requests.post(webhook, json={"content": message}, timeout=10)


# 통합
def notify(alerts):
    if not alerts:
        return
    message = "🚨 데이터 품질 경고\n" + "\n".join(alerts)
    send_slack(message)
    send_discord(message)


alerts = detect_anomaly()
notify(alerts)
