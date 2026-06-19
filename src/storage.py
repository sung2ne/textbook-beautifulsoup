import pandas as pd
from datetime import timedelta


class HeadlineStorage:
    def archive_older_than(self, days: int = 90, archive_dir: str = "archive"):
        Path(archive_dir).mkdir(exist_ok=True)
        cutoff = datetime.utcnow() - timedelta(days=days)

        with sqlite3.connect(self.db_path) as conn:
            df = pd.read_sql(
                "SELECT * FROM headlines WHERE scraped_at < ?",
                conn,
                params=(cutoff,)
            )
            if df.empty:
                return 0

            archive_path = f"{archive_dir}/headlines_pre_{cutoff:%Y%m%d}.parquet"
            df.to_parquet(archive_path, index=False)

            conn.execute("DELETE FROM headlines WHERE scraped_at < ?", (cutoff,))
            conn.commit()

            return len(df)
