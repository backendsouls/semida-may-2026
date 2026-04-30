FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY api ./api

# Install dependencies for this package
RUN uv sync --frozen --package api

EXPOSE 8004
CMD ["uv", "run", "--package", "api", "python", "api/src/api/app.py"]
