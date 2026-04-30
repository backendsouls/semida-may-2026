FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY management-service ./management-service

# Install dependencies for this package
RUN uv sync --frozen --package management-service

EXPOSE 8000
ENV PYTHONPATH=/app/management-service/src
CMD ["sh", "-c", "uv run --package management-service python management-service/src/management_service/manage.py migrate --noinput && uv run --package management-service python management-service/src/management_service/manage.py runserver 0.0.0.0:8000"]
