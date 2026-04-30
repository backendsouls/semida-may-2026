FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY silver ./silver

# Install dependencies for this package
RUN uv sync --frozen --package silver

EXPOSE 8002
CMD ["uv", "run", "--package", "silver", "python", "silver/src/silver/app.py"]
