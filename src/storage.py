import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
from decimal import Decimal
from src.models import ProductSnapshot, WatchTarget


class PriceStorage:
    SCHEMA = """
        CREATE TABLE IF NOT EXISTS watch_targets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL UNIQUE,
            nickname TEXT NOT NULL,
            target_price NUMERIC(10, 2),
            enabled BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS product_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            name TEXT,
            price NUMERIC(10, 2),
            currency TEXT,
            in_stock BOOLEAN,
            captured_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            image_url TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_snapshots_url ON product_snapshots(url);
        CREATE INDEX IF NOT EXISTS idx_snapshots_captured ON product_snapshots(captured_at);
        CREATE INDEX IF NOT EXISTS idx_snapshots_url_captured ON product_snapshots(url, captured_at);
    """

    def __init__(self, db_path="data/prices.db"):
        Path(db_path).parent.mkdir(exist_ok=True)
        self.db_path = db_path
        with sqlite3.connect(db_path) as conn:
            conn.executescript(self.SCHEMA)

    def add_target(self, target: WatchTarget) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute("""
                INSERT INTO watch_targets (url, nickname, target_price, enabled)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(url) DO UPDATE SET
                    nickname = excluded.nickname,
                    target_price = excluded.target_price,
                    enabled = excluded.enabled
            """, (str(target.url), target.nickname,
                  float(target.target_price) if target.target_price else None,
                  target.enabled))
            return cur.lastrowid

    def list_targets(self, enabled_only: bool = True) -> list[dict]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            sql = "SELECT * FROM watch_targets"
            if enabled_only:
                sql += " WHERE enabled = 1"
            return [dict(row) for row in conn.execute(sql)]

    def save_snapshot(self, snapshot: ProductSnapshot) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute("""
                INSERT INTO product_snapshots
                    (url, name, price, currency, in_stock, captured_at, image_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                str(snapshot.url),
                snapshot.name,
                float(snapshot.price),
                snapshot.currency,
                snapshot.in_stock,
                snapshot.captured_at,
                str(snapshot.image_url) if snapshot.image_url else None,
            ))
            return cur.lastrowid

    def latest_snapshot(self, url: str) -> dict | None:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("""
                SELECT * FROM product_snapshots
                WHERE url = ?
                ORDER BY captured_at DESC
                LIMIT 1
            """, (url,)).fetchone()
            return dict(row) if row else None

    def previous_snapshot(self, url: str) -> dict | None:
        """현재 스냅샷 직전(=두 번째 최신)을 반환."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("""
                SELECT * FROM product_snapshots
                WHERE url = ?
                ORDER BY captured_at DESC
                LIMIT 1 OFFSET 1
            """, (url,)).fetchone()
            return dict(row) if row else None

    def price_history(self, url: str, days: int = 30) -> list[dict]:
        cutoff = datetime.utcnow() - timedelta(days=days)
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            return [dict(row) for row in conn.execute("""
                SELECT * FROM product_snapshots
                WHERE url = ? AND captured_at >= ?
                ORDER BY captured_at
            """, (url, cutoff))]
