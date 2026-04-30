FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY . .
RUN uv sync --frozen

EXPOSE 8001
CMD ["uv", "run", "python", "src/bronze/app.py"]
