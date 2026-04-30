FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY gold ./gold

# Install dependencies for this package
RUN uv sync --frozen --package gold

EXPOSE 8003
CMD ["uv", "run", "--package", "gold", "python", "gold/src/gold/app.py"]
