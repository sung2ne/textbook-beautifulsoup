# Stage 1: 빌드
FROM python:3.12-slim AS builder

RUN pip install --no-cache-dir uv

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-cache


# Stage 2: 런타임
FROM python:3.12-slim

WORKDIR /app

# venv만 복사
COPY --from=builder /app/.venv /app/.venv
COPY src/ src/

ENV PATH="/app/.venv/bin:$PATH"

CMD ["celery", "-A", "src.celery_app", "worker", "--loglevel=info"]
