FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY . .
RUN uv sync --frozen

EXPOSE 8000
ENV PYTHONPATH=/app/src
CMD ["uv", "run", "python", "src/management_service/manage.py", "runserver", "0.0.0.0:8000"]
