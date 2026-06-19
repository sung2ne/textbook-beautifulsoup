import sqlite3
from datetime import datetime, timedelta


class AlertHistory:
    SCHEMA = """
        CREATE TABLE IF NOT EXISTS price_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            alert_type TEXT NOT NULL,  -- 'target_reached', 'stock_out', 'price_drop' 등
            alerted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE INDEX IF NOT EXISTS idx_alerts_url_type ON price_alerts(url, alert_type);
    """

    def __init__(self, db_path="data/prices.db"):
        self.db_path = db_path
        with sqlite3.connect(db_path) as conn:
            conn.executescript(self.SCHEMA)

    def has_recent_alert(self, url: str, alert_type: str, within_hours: int = 24) -> bool:
        cutoff = datetime.utcnow() - timedelta(hours=within_hours)
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("""
                SELECT 1 FROM price_alerts
                WHERE url = ? AND alert_type = ? AND alerted_at >= ?
                LIMIT 1
            """, (url, alert_type, cutoff)).fetchone()
            return row is not None

    def record(self, url: str, alert_type: str):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO price_alerts (url, alert_type) VALUES (?, ?)
            """, (url, alert_type))
            conn.commit()
