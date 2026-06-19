import pandas as pd
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ScrapingMetrics:
    job_name: str
    started_at: datetime = field(default_factory=datetime.utcnow)
    urls_attempted: int = 0
    urls_succeeded: int = 0
    urls_failed: int = 0
    rows_extracted: int = 0
    rows_validated: int = 0
    duration_seconds: float = 0.0

    @property
    def success_rate(self):
        return self.urls_succeeded / max(self.urls_attempted, 1)

    @property
    def validation_rate(self):
        return self.rows_validated / max(self.rows_extracted, 1)

    def to_dict(self):
        return {
            **self.__dict__,
            "success_rate": self.success_rate,
            "validation_rate": self.validation_rate,
        }


# 사용
metrics = ScrapingMetrics(job_name="quotes_daily")
# ... 작업 ...
metrics.urls_attempted = 10
metrics.urls_succeeded = 9
metrics.rows_extracted = 90
metrics.rows_validated = 88
metrics.duration_seconds = 12.5

print(metrics.to_dict())
