FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY pyproject.toml .
COPY packages/ packages/
COPY services/browser-worker/ services/browser-worker/
RUN pip install --no-cache-dir -e packages/shared \
    -e packages/contracts \
    -e packages/agent-protocol \
    -e packages/evidence-schema \
    -e packages/product-model \
    -e packages/product-intent-graph \
    -e packages/cognitive-runtime \
    -e services/browser-worker

USER 1000:1000
CMD ["python", "-m", "autoqa_browser"]
