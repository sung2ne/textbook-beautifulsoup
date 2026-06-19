import click
from decimal import Decimal
from src.storage import PriceStorage
from src.models import WatchTarget


@click.group()
def cli():
    """가격 모니터링 CLI."""


@cli.command()
@click.argument("url")
@click.argument("nickname")
@click.option("--target", type=float, help="목표가")
def add(url, nickname, target):
    """추적 대상 추가."""
    storage = PriceStorage()
    target_model = WatchTarget(
        url=url,
        nickname=nickname,
        target_price=Decimal(str(target)) if target else None,
    )
    storage.add_target(target_model)
    click.echo(f"등록: {nickname}")


@cli.command()
def list():
    """추적 대상 목록."""
    storage = PriceStorage()
    targets = storage.list_targets(enabled_only=False)
    for t in targets:
        status = "✓" if t["enabled"] else "✗"
        click.echo(f"{status} {t['nickname']} — target={t['target_price']}")


@cli.command()
@click.argument("url")
def history(url):
    """가격 이력."""
    storage = PriceStorage()
    snaps = storage.price_history(url, days=30)
    for s in snaps:
        click.echo(f"{s['captured_at']}: {s['price']} ({'재고' if s['in_stock'] else '품절'})")


if __name__ == "__main__":
    cli()
