FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY . .
RUN uv sync --frozen

EXPOSE 8002
CMD ["uv", "run", "python", "src/silver/app.py"]
