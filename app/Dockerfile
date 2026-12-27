FROM python:3.13-alpine AS builder

WORKDIR /app

RUN python3 -m venv /venv

COPY app/requirements.txt ./
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.13-alpine

RUN apk --no-cache add curl && adduser -D game-picks

WORKDIR /srv

COPY --from=builder --chown=game-picks:game-picks /venv /venv
COPY --chown=game-picks:game-picks app/ ./app/

USER game-picks

ENV PATH="/venv/bin:$PATH"

CMD ["python3", "-m", "app.main"]

EXPOSE 8000

HEALTHCHECK --interval=10s --timeout=5s --start-period=10s \
    CMD curl -fsS http://127.0.0.1:8000/health || exit 1

LABEL maintainer="daretodream666"
LABEL project="game-picks"
LABEL version="0.1"
