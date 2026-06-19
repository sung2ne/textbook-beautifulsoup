from src.models import ProductSnapshot


def discord_embed_for_price(nickname, url, snapshot: ProductSnapshot, message: str):
    """상품 알림용 Discord 임베드."""
    color = 0x00FF00 if "목표가" in message else (0xFF9900 if "급등" in message else 0xFF0000 if "소진" in message else 0x808080)

    return {
        "title": nickname,
        "description": message,
        "url": str(url),
        "color": color,
        "fields": [
            {"name": "현재가", "value": f"{snapshot.price} {snapshot.currency}", "inline": True},
            {"name": "재고", "value": "있음" if snapshot.in_stock else "품절", "inline": True},
        ],
        "thumbnail": {"url": str(snapshot.image_url)} if snapshot.image_url else None,
        "timestamp": snapshot.captured_at.isoformat(),
    }


def alert_discord_price(nickname, url, snapshot, message):
    embed = discord_embed_for_price(nickname, url, snapshot, message)
    return send_discord(message=f"**{nickname}**", embeds=[embed])
