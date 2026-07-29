FROM python:3.13-slim

WORKDIR /app

COPY . .

RUN pip install uv
RUN uv sync

ENV PYTHONUNBUFFERED=1

CMD ["uv", "run", "python", "-m", "app.main"]