from src.alerts.discord import alert_discord_price
from src.alerts.slack import alert_slack_price


def send_alert(nickname, url, message, snapshot):
    alert_discord_price(nickname, url, snapshot, message)
    alert_slack_price(nickname, url, snapshot, message)
