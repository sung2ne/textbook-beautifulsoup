from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, HttpUrl, Field
from typing import Optional


class ProductSnapshot(BaseModel):
    """특정 시점의 상품 정보 스냅샷."""
    url: HttpUrl
    name: str = Field(min_length=1, max_length=500)
    price: Decimal = Field(ge=0)
    currency: str = Field(default="KRW", max_length=10)
    in_stock: bool = True
    captured_at: datetime = Field(default_factory=datetime.utcnow)
    image_url: Optional[HttpUrl] = None


class WatchTarget(BaseModel):
    """가격을 추적할 상품 등록."""
    url: HttpUrl
    nickname: str = Field(min_length=1, max_length=100)
    target_price: Optional[Decimal] = Field(default=None, ge=0)
    enabled: bool = True
