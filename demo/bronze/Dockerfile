FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY bronze ./bronze

# Install dependencies for this package
RUN uv sync --frozen --package bronze

EXPOSE 8001
CMD ["uv", "run", "--package", "bronze", "python", "bronze/src/bronze/app.py"]
