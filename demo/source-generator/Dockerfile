FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy workspace configuration
COPY pyproject.toml uv.lock ./

# Copy the specific package
COPY source-generator ./source-generator

# Install dependencies for this package
RUN uv sync --frozen --package source-generator

EXPOSE 8005
CMD ["uv", "run", "--package", "source-generator", "python", "source-generator/src/source_generator/app.py"]
