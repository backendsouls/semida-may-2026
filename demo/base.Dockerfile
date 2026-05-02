# --- Shared Base Image ---
# This image contains all 3rd party dependencies for the entire workspace.
# Build this first: docker build -t medallion-pipeline-base -f Dockerfile.base .

FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy workspace configuration and all project metadata to enable a single dependency sync
COPY pyproject.toml uv.lock ./
COPY api/pyproject.toml ./api/
COPY bronze/pyproject.toml ./bronze/
COPY silver/pyproject.toml ./silver/
COPY gold/pyproject.toml ./gold/
COPY data-handoff/pyproject.toml ./data-handoff/
COPY management-service/pyproject.toml ./management-service/
COPY source-generator/pyproject.toml ./source-generator/
COPY medallion-core/pyproject.toml ./medallion-core/

# Download and install all 3rd party dependencies once
# We use --no-install-workspace because the code isn't here yet
RUN uv sync --frozen --no-install-workspace
