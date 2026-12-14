FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY server.py check_access.py docker_entrypoint.py ./
COPY web ./web

RUN mkdir -p /app/runtime

EXPOSE 8775

CMD ["python", "docker_entrypoint.py"]
